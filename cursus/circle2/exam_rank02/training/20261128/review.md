# 2026-11-28 練習記録

## 1. paramsum（Level 3）
### 1回目: ❌ FAIL（直すのは2か所だけ）

1. **コンパイルエラー**: `av` を使っていない（`unused parameter 'av'`）→ main の最初に `(void)av;` を書く
2. **最後の改行がない** → `return` の前に `write(1, "\n", 1);`

2か所を補えば、0個・1個・6個・9個・10個・120個すべて正しい。

### 良かった点
- 数字を1桁ずつ出す再帰（put_nbr）を自力で書けた。コメントで 160 → 16 → 1 と分解を考えたのも正しい
- 「itoa みたいなもの」という発想は正しい。write で数字を出すには、1桁ずつ文字に変える必要がある

### 覚えること
- `int main(int argc, char **argv)` で argv を使わないときは `(void)argv;`（引数の数だけを使う問題で必要になる）
- put_nbr は Level 3 で何度も使う（add_prime_sum・tab_mult・paramsum）。この形を丸暗記する

### 2回目: ✅ PASS
`(void)av;` と最後の改行を追加。0〜120個の引数すべて正しい。不要だった `ac == 1` の分岐も消してすっきりした。

## 2. ft_split（Level 4）
### 1回目: ❌ ギブアップ → 解説

#### できていたこと
- 「単語を数える関数（count_word）を作る」という方針は正しい
- 区切り文字（スペース・タブ）で判定する if、malloc の後の NULL チェックの発想も正しい

#### 間違い
| 行 | 書いたもの | 正しくは | 理由 |
|----|-----------|----------|------|
| 1 | `#include<stdlib.c>` | `#include <stdlib.h>` | ヘッダは `.h`。`.c` だとファイルが見つからずコンパイル停止 |
| 10 | `malloc(str * char + 1)` | `malloc(sizeof(char *) * (単語数 + 1))` | 確保するのは「ポインタ（`char *`）× 単語数 + 最後の NULL 1個分」 |
| 17 | `' '` と `'\t'` だけ | `'\n'` も | subject に `spaces/tabs/new lines` とある |
| 20 | `p[i] = str[i]` | 単語ごとに malloc してコピー | `p[i]` は文字列（`char *`）、`str[i]` は1文字（`char`）で型が違う |

#### 形の図
```
str = "  hello  world "

res ──→ [ 0 ] ──→ "hello\0"   ← malloc(5 + 1)
        [ 1 ] ──→ "world\0"   ← malloc(5 + 1)
        [ 2 ] = NULL           ← 最後の印
        ↑ malloc(sizeof(char *) * (2 + 1))
```

#### 手順
1. 単語を数える（count_words）
2. 「単語数 + 1」個分のポインタの箱を malloc する
3. 単語ごとに: 空白を飛ばす → 長さを数える → `長さ + 1` を malloc → 1文字ずつコピー → 最後に `\0`
4. 最後の箱に NULL を入れる

#### 解答（配列の書き方で統一）
```c
#include <stdlib.h>

int	is_sep(char c)
{
	return (c == ' ' || c == '\t' || c == '\n');
}

int	count_words(char *str)
{
	int	i;
	int	count;

	i = 0;
	count = 0;
	while (str[i])
	{
		while (str[i] && is_sep(str[i]))
			i++;
		if (str[i])
			count++;
		while (str[i] && !is_sep(str[i]))
			i++;
	}
	return (count);
}

char	**ft_split(char *str)
{
	char	**res;
	int		i;
	int		w;
	int		len;
	int		k;

	res = malloc(sizeof(char *) * (count_words(str) + 1));
	if (!res)
		return (NULL);
	i = 0;
	w = 0;
	while (str[i])
	{
		while (str[i] && is_sep(str[i]))
			i++;
		if (!str[i])
			break ;
		len = 0;
		while (str[i + len] && !is_sep(str[i + len]))
			len++;
		res[w] = malloc(len + 1);
		if (!res[w])
			return (NULL);
		k = 0;
		while (k < len)
		{
			res[w][k] = str[i + k];
			k++;
		}
		res[w][k] = '\0';
		w++;
		i += len;
	}
	res[w] = NULL;
	return (res);
}
```

### 2回目（解答を見て書き直し）: ❌ FAIL（直すのは4か所。考え方は完成）

| 行 | 書いたもの | 正しくは | 症状 |
|----|-----------|----------|------|
| 6 | `char count_words(char *str);` | `int count_words(char *str)` | 行末の `;` でコンパイルエラー。戻り値も int（char だと 127 個を超えると壊れる） |
| 29 | `(count_words(str) + 1);` | `(count_words(str) + 1));` | `)` が1つ足りずコンパイルエラー |
| 48 | `i++;` | `k++;` | k が増えないので**無限ループ**（コピー用の while は k で回す） |

この3か所を直せば全6ケース正しく、メモリリークもなし。

### 学び
- 理解ではなく**タイプミス**で落ちている。本番では書き終わったら必ずコンパイルしてから push する
- 「while の条件に使っている変数を、中で増やしているか」を確認する（`while (k < len)` なら中で `k++`）
