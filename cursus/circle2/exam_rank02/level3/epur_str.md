# epur_str（program / write）

## 問題文

```
Assignment name  : epur_str
Expected files   : epur_str.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that takes a string and displays it with exactly one space
between words, and no spaces or tabs at the beginning or at the end, followed
by a newline.

A word is a part of the string separated by spaces or tabs.

If the number of arguments is not 1, or if there are no words, display only a
newline.

Examples:

$> ./epur_str "  See Jack   run  " | cat -e
See Jack run$
$> ./epur_str "\thello\t world" | cat -e
hello world$
$> ./epur_str | cat -e
$
$>
```

### 日本語訳

文字列を受け取り、単語の間をちょうどスペース1個にし、先頭と末尾にスペースやタブを付けずに表示し、最後に改行を出すプログラムを書け。

単語とは、スペースかタブで区切られた部分のこと。

引数が1個でない、または単語がなければ、改行だけを表示する。

## 解答

単語の間をスペース1個にし、先頭と末尾の空白を消す（空白はスペースとタブ）。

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
				write(1, " ", 1);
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

「単語の前に区切りを出す（最初の単語を除く）」と考えると、末尾に余計な空白が出ない。

## 解説

**考え方：** 空白なら進む。空白でなければ、単語を最後まで出す。2個目の単語からは、出す前に空白を1個出す。

`"  ab  cd "` のとき：

| 見ている所 | すること | ここまでの出力 |
|---|---|---|
| 空白2個 | 進むだけ | （なし） |
| `ab` | 最初の単語なので、そのまま出す | `ab` |
| 空白2個 | 進むだけ | `ab` |
| `cd` | 空白を1個出してから出す | `ab cd` |
| 空白1個 | 進むだけで終わり | `ab cd` |

**なんで？**

- **空白を「単語の後」でなく「前」に出すのは？** 後に出すと、最後の単語の後ろにも空白が残るから
- **`first` は何？** 「まだ1個も単語を出していない」という印。1個出したら 0 にする
