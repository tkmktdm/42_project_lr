# paramsum（program / write）

## 問題文

```
Assignment name  : paramsum
Expected files   : paramsum.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a program that displays the number of arguments passed to it, followed
by a newline.

If there are no arguments, display 0 followed by a newline.

Examples:

$> ./paramsum "1" "2" "3" | cat -e
3$
$> ./paramsum "a" | cat -e
1$
$> ./paramsum | cat -e
0$
$>
```

### 日本語訳

渡された引数の数を表示し、最後に改行を出すプログラムを書け。

引数がなければ 0 と改行を表示する。

## 解答

渡された引数の数を出力する（引数なしなら `0`）。

```c
#include <unistd.h>

void	put_nbr(int n)
{
	char c;

	if (n >= 10)
		put_nbr(n / 10);
	c = n % 10 + '0';
	write(1, &c, 1);
}

int	main(int ac, char **av)
{
	(void)av;
	put_nbr(ac - 1);
	write(1, "\n", 1);
	return (0);
}
```

## 解説

**考え方：** `ac` はプログラム名も数に入っている。だから引数の数は `ac - 1`。

数字は write でそのまま出せないので、put_nbr で1桁ずつ出す。`160` のとき：

| 呼び出し | 先にすること | 出す文字 |
|---|---|---|
| `put_nbr(160)` | `put_nbr(16)` を呼ぶ | 最後に `0` |
| `put_nbr(16)` | `put_nbr(1)` を呼ぶ | 次に `6` |
| `put_nbr(1)` | 10 より小さいので呼ばない | 最初に `1` |

**なんで？**

- **先に自分を呼ぶのは？** 上の桁から出したいから。奥の `1` が先に出て、戻りながら `6`、`0` が出る
- **`+ '0'` は？** 数字の 6 を、文字の `'6'` に変えるため
- **`(void)av;` は？** 使わない引数があると `-Werror` で落ちるため。「使わない」と伝える1行
