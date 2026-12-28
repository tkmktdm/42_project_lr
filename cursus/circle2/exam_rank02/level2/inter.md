# inter（program / write）

## 問題文

```
Assignment name  : inter
Expected files   : inter.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes two strings and displays, without duplicates, the
characters that appear in both strings, in the order they appear in the first
string, followed by a newline.

If the number of arguments is not 2, display only a newline.

Examples:

$> ./inter "hello" "world" | cat -e
lo$
$> ./inter "programming" "gaming" | cat -e
gamin$
$> ./inter | cat -e
$
$>
```

### 日本語訳

2つの文字列を受け取り、両方に出てくる文字を、1つ目の文字列での順番で、重複なしに表示し、最後に改行を出すプログラムを書け。

引数が2個でなければ、改行だけを表示する。

## 解答

`./inter s1 s2` — 両方に含まれる文字を、s1 に出てくる順で重複なしに出力する。

```c
#include <unistd.h>

void	solve(char *s1, char *s2)
{
	int in_s2[256] = {0};
	int i = 0;
	unsigned char c;

	while (s2[i])
	{
		c = s2[i];
		in_s2[c] = 1;
		i++;
	}
	i = 0;
	while (s1[i])
	{
		c = s1[i];
		if (in_s2[c] == 1)
		{
			write(1, &c, 1);
			in_s2[c] = 0;
		}
		i++;
	}
}

int	main(int ac, char **av)
{
	if (ac == 3)
		solve(av[1], av[2]);
	write(1, "\n", 1);
	return (0);
}
```

## 解説

**考え方：** s2 の文字に印を付ける → s1 を前から見て、印があれば出す → 出したら印を消す。

`in_s2[256]` は文字ごとのチェック欄。`'a'` は数でいうと 97 なので、`in_s2['a']` は `in_s2[97]` と同じ箱。

`s1 = "abca"`、`s2 = "cax"` のとき：

**① s2 に印を付ける**

| s2 の文字 | すること |
|---|---|
| c | `in_s2['c'] = 1` |
| a | `in_s2['a'] = 1` |
| x | `in_s2['x'] = 1` |

**② s1 を前から見る**

| s1 の文字 | 印 | すること |
|---|---|---|
| a | 1 | 出す → 印を 0 に |
| b | 0 | 何もしない |
| c | 1 | 出す → 印を 0 に |
| a | 0（さっき消した） | 何もしない |

→ 出力は `ac`

**なんで？**

- **印を消すのは？** s1 に同じ文字が2回出てきても、2回目は印が 0 なので出さない。これで重複なしになる
- **`unsigned char c` に入れるのは？** `char` は 128 以上の文字でマイナスになることがある。マイナスの添字は配列の外を読んでしまう
- **`= {0}` は？** 256 個全部を 0 で始めるため。書かないと、中身が決まっていない
- **s1 の順番で出るのは？** ② で s1 を前から見ているから。s2 の順番は関係ない
