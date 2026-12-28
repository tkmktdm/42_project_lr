# pgcd（program / printf, atoi, malloc, free）

## 問題文

```
Assignment name  : pgcd
Expected files   : pgcd.c
Allowed functions: printf, atoi, malloc, free
--------------------------------------------------------------------------------

Write a program that takes two strings representing strictly positive
integers, and displays their greatest common divisor, followed by a newline.

If the number of arguments is not 2, display only a newline.

Examples:

$> ./pgcd "42" "10" | cat -e
2$
$> ./pgcd "14" "77" | cat -e
7$
$> ./pgcd | cat -e
$
$>
```

### 日本語訳

1以上の整数を表す2つの文字列を受け取り、最大公約数を表示し、最後に改行を出すプログラムを書け。

引数が2個でなければ、改行だけを表示する。

## 解答

2つの正の整数の最大公約数を出力する。引数が2個でなければ `\n`。

```c
#include <stdio.h>
#include <stdlib.h>

int	main(int ac, char **av)
{
	int a;
	int b;
	int tmp;

	if (ac == 3)
	{
		a = atoi(av[1]);
		b = atoi(av[2]);
		while (b != 0)
		{
			tmp = a % b;
			a = b;
			b = tmp;
		}
		printf("%d", a);
	}
	printf("\n");
	return (0);
}
```

## 解説

**考え方：** 「割った余り」と入れ替え続ける。余りが 0 になったとき、残った `a` が最大公約数。

`42` と `12` のとき：

| a | b | 余り（a % b） |
|---|---|---|
| 42 | 12 | 6 |
| 12 | 6 | 0 |
| 6 | 0 | 終わり。答えは **6** |

**なんで？**

- **余りに変えてもいいのは？** 42 と 12 の両方を割れる数は、余りの 6 も必ず割れる。だから小さい数の組に替えても答えは変わらない
- **`tmp` は？** `a = b` をすると、元の `a` が消えて余りを計算できなくなる。先に余りをよけておく
- **`a` より `b` が大きいときは？** 1回目で自動的に入れ替わるので、そのままでよい
