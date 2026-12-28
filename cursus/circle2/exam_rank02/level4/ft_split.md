# ft_split（function / malloc）

## 問題文

```
Assignment name  : ft_split
Expected files   : ft_split.c
Allowed functions: malloc
--------------------------------------------------------------------------------

Write a function that splits a string into words, and returns them as a
NULL-terminated array of strings.

A word is a part of the string separated by spaces, tabs, newlines, or the
start/end of the string.

Your function must be declared as follows:

char	**ft_split(char *str);
```

### 日本語訳

文字列を単語に分け、最後が NULL の文字列の配列として返す関数を書け。

単語とは、スペース・タブ・改行・文字列の先頭/末尾で区切られた部分のこと。

## 解答

`char **ft_split(char *str);` — スペース・タブ・改行で区切り、最後が NULL の配列を返す。

```c
#include <stdlib.h>

int	is_sp(char c)
{
	return (c == ' ' || c == '\t' || c == '\n');
}

int	count_words(char *str)
{
	int i = 0;
	int n = 0;

	while (str[i])
	{
		if (is_sp(str[i]))
			i++;
		else
		{
			n++;
			while (str[i] && !is_sp(str[i]))
				i++;
		}
	}
	return (n);
}

char	*dup_word(char *s)
{
	int i = 0;
	char *res;

	while (s[i] && !is_sp(s[i]))
		i++;
	res = malloc(i + 1);
	if (!res)
		return (NULL);
	i = 0;
	while (s[i] && !is_sp(s[i]))
	{
		res[i] = s[i];
		i++;
	}
	res[i] = '\0';
	return (res);
}

char	**ft_split(char *str)
{
	int i = 0;
	int w = 0;
	char **res;

	res = malloc(sizeof(char *) * (count_words(str) + 1));
	if (!res)
		return (NULL);
	while (str[i])
	{
		if (is_sp(str[i]))
			i++;
		else
		{
			res[w] = dup_word(&str[i]);
			w++;
			while (str[i] && !is_sp(str[i]))
				i++;
		}
	}
	res[w] = NULL;
	return (res);
}
```

## 解説

**考え方：** 単語を数える → 箱を用意する → 単語を1つずつコピーして入れる → 最後に NULL。関数を3つに分けると楽。

`"  hello  world "` のとき：

```
count_words → 2

res[0] → "hello\0"
res[1] → "world\0"
res[2] = NULL       ← ここで終わりの印
```

| 関数 | 役目 |
|---|---|
| `count_words` | 単語の数を返す |
| `dup_word` | 単語1つ分をコピーして返す（ft_strdup の、空白で止まる版） |
| `ft_split` | 箱を作って、`dup_word` の結果を並べる |

**なんで？**

- **`+ 1` が2か所あるのは？** 箱の方は最後の NULL の分。単語の方は最後の `\0` の分
- **`sizeof(char *)` は？** 箱に入れるのは文字ではなく「文字列の場所」だから
- **`&str[i]` は？** 「i 文字目から始まる文字列」を渡すため
- **コピーのあとに while があるのは？** `dup_word` は `i` を動かさない。自分で単語の終わりまで進めないと、同じ単語を何度も数えてしまう
- **`count_words` と `ft_split` の while が同じ形なのは？** どちらも「空白なら進む。空白でなければ単語を終わりまで」。この形を1つ覚えれば両方書ける
