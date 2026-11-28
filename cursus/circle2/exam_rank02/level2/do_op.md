# do_op（program / atoi, printf, write）

## 問題文

```
Assignment name  : do_op
Expected files   : do_op.c
Allowed functions: atoi, printf, write
--------------------------------------------------------------------------------

Write a program that takes three arguments: a number, an operator, and another
number. The operator is one of: + - * / %

It displays the result of the operation, followed by a newline.

If the number of arguments is not 3, display only a newline.

You can assume the input is always valid and the result fits in an int.
Division or modulo by 0 will not be tested.

Examples:

$> ./do_op "123" "*" "456" | cat -e
56088$
$> ./do_op "10" "%" "3" | cat -e
1$
$> ./do_op "-5" "+" "2" | cat -e
-3$
$> ./do_op | cat -e
$
$>
```

### 日本語訳

3つの引数（数・演算子・数）を受け取るプログラムを書け。演算子は + - * / % のどれか。

計算結果を表示し、最後に改行を出す。

引数が3個でなければ、改行だけを表示する。

入力は常に正しく、結果は int に収まると考えてよい。0 での割り算・余りはテストされない。

## 解答

`./do_op "1" "+" "2"` → `3`。演算子は `+ - * / %`。引数が3個でなければ `\n`。
0除算はテストされない。

```c
#include <stdio.h>
#include <stdlib.h>

int	main(int argc, char **argv)
{
	int	a;
	int	b;
	char	op;

	if (argc == 4)
	{
		a = atoi(argv[1]);
		b = atoi(argv[3]);
		op = argv[2][0];
		if (op == '+')
			printf("%d", a + b);
		else if (op == '-')
			printf("%d", a - b);
		else if (op == '*')
			printf("%d", a * b);
		else if (op == '/')
			printf("%d", a / b);
		else if (op == '%')
			printf("%d", a % b);
	}
	printf("\n");
	return (0);
}
```
