# expand_str（program / write）

## 問題文

```
Assignment name  : expand_str
Expected files   : expand_str.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes a string and displays it with exactly three spaces
between words, and no spaces or tabs at the beginning or at the end, followed
by a newline.

A word is a part of the string separated by spaces or tabs.

If the number of arguments is not 1, or if there are no words, display only a
newline.

Examples:

$> ./expand_str "  See Jack   run  " | cat -e
See   Jack   run$
$> ./expand_str | cat -e
$
$>
```

### 日本語訳

文字列を受け取り、単語の間をちょうどスペース3個にし、先頭と末尾にスペースやタブを付けずに表示し、最後に改行を出すプログラムを書け。

単語とは、スペースかタブで区切られた部分のこと。

引数が1個でない、または単語がなければ、改行だけを表示する。

## 解答

epur_str と同じで、区切りがスペース **3 個**になる。

```c
#include <unistd.h>

int	is_sp(char c)
{
	return (c == ' ' || c == '\t');
}

void	solve(char *s)
{
	int i = 0;
	int first = 1;

	while (s[i])
	{
		if (is_sp(s[i]))
			i++;
		else
		{
			if (!first)
				write(1, "   ", 3);
			first = 0;
			while (s[i] && !is_sp(s[i]))
			{
				write(1, &s[i], 1);
				i++;
			}
		}
	}
}

int	main(int ac, char **av)
{
	if (ac == 2)
		solve(av[1]);
	write(1, "\n", 1);
	return (0);
}
```

## 解説

**考え方：** epur_str とまったく同じ。違うのは次の1行だけ。

| 問題 | 単語の間に出すもの |
|---|---|
| epur_str | `write(1, " ", 1);` |
| expand_str | `write(1, "   ", 3);` |

**気をつける所：** 空白を3個にしたら、最後の数字も `3` にする。`1` のままだと1個しか出ない。
