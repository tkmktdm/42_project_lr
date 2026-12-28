# rstr_capitalizer（program / write）

## 問題文

```
Assignment name  : rstr_capitalizer
Expected files   : rstr_capitalizer.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes one or more strings. For each argument, it puts the
last letter of each word in uppercase and all other letters in lowercase, then
displays the result followed by a newline.

A word is a part of the string separated by spaces or tabs.

If there are no arguments, display only a newline.

Examples:

$> ./rstr_capitalizer "hello WORLD" | cat -e
hellO worlD$
$> ./rstr_capitalizer "a FiRSt LiTTlE TESt" "second" | cat -e
A firsT littlE tesT$
seconD$
$> ./rstr_capitalizer | cat -e
$
$>
```

### 日本語訳

1つ以上の文字列を受け取るプログラムを書け。引数ごとに、各単語の最後の文字を大文字に、それ以外の文字を小文字にして表示し、改行を出す。

単語とは、スペースかタブで区切られた部分のこと。

引数がなければ、改行だけを表示する。

## 解答

各単語の**最後の文字**を大文字、それ以外を小文字にする。引数は複数あり、1つ出力するごとに `\n`。引数なしなら `\n`。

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
		if (c >= 'a' && c <= 'z' && (s[i + 1] == '\0' || is_sp(s[i + 1])))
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

**考え方：** いったん小文字にする → その文字が単語の**最後**なら大文字に戻す → 出す。

`"heLLo you"` のとき、最後の文字かどうかは**次の文字**で分かる：

| 文字 | 次の文字 | 出す文字 |
|---|---|---|
| L（2つ目） | o | `l` |
| o | 空白 | `O` |
| u | `\0`（終わり） | `U` |

出力は `hellO yoU`。

**なんで？**

- **先に小文字にするのは？** 元が大文字でも小文字でも、同じ扱いにできるから
- **`s[i + 1] == '\0'` も見るのは？** 文の最後の単語には、後ろに空白がないから
- **main が while なのは？** 引数が何個でも、全部処理する問題だから。1個ごとに改行を出す
