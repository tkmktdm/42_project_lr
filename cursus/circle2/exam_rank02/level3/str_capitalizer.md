# str_capitalizer（program / write）

## 問題文

```
Assignment name  : str_capitalizer
Expected files   : str_capitalizer.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes one or more strings. For each argument, it puts the
first letter of each word in uppercase and all other letters in lowercase,
then displays the result followed by a newline.

A word is a part of the string separated by spaces or tabs.

If there are no arguments, display only a newline.

Examples:

$> ./str_capitalizer "hello WORLD" | cat -e
Hello World$
$> ./str_capitalizer "a FiRSt LiTTlE TESt" "second" | cat -e
A First Little Test$
Second$
$> ./str_capitalizer | cat -e
$
$>
```

### 日本語訳

1つ以上の文字列を受け取るプログラムを書け。引数ごとに、各単語の最初の文字を大文字に、それ以外の文字を小文字にして表示し、改行を出す。

単語とは、スペースかタブで区切られた部分のこと。

引数がなければ、改行だけを表示する。

## 解答

各単語の**最初の文字**を大文字、それ以外を小文字にする。引数の扱いは rstr_capitalizer と同じ。

```c
#include <unistd.h>

int	is_sp(char c)
{
	return (c == ' ' || c == '\t');
}

void	solve(char *s)
{
	int i = 0;
	char c;

	while (s[i])
	{
		c = s[i];
		if (c >= 'A' && c <= 'Z')
			c = c + 32;
		if (c >= 'a' && c <= 'z' && (i == 0 || is_sp(s[i - 1])))
			c = c - 32;
		write(1, &c, 1);
		i++;
	}
}

int	main(int ac, char **av)
{
	int i = 1;

	if (ac == 1)
		write(1, "\n", 1);
	while (i < ac)
	{
		solve(av[i]);
		write(1, "\n", 1);
		i++;
	}
	return (0);
}
```

## 解説

**考え方：** いったん小文字にする → その文字が単語の**最初**なら大文字に戻す → 出す。

`"heLLo you"` のとき、最初の文字かどうかは**前の文字**で分かる：

| 文字 | 前の文字 | 出す文字 |
|---|---|---|
| h | なし（`i == 0`） | `H` |
| e | h | `e` |
| y | 空白 | `Y` |

出力は `Hello You`。

**なんで？**

- **`i == 0` を先に見るのは？** 先頭には前の文字がない。`s[-1]` を見ると配列の外になる。`||` は左が正しければ右を見ないので安全
- **rstr_capitalizer との違いは？** 見るのが「前」か「次」かだけ
