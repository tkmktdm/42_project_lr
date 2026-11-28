# ft_swap（function）

## 問題文

```
Assignment name  : ft_swap
Expected files   : ft_swap.c
Allowed functions: None
--------------------------------------------------------------------------------

Write a function that swaps the values of two integers whose addresses are
given as parameters.

Your function must be declared as follows:

void	ft_swap(int *a, int *b);
```

### 日本語訳

アドレスで渡された2つの整数の値を入れ替える関数を書け。

## 解答

`void ft_swap(int *a, int *b);`

```c
void	ft_swap(int *a, int *b)
{
	int	tmp;

	tmp = *a;
	*a = *b;
	*b = tmp;
}
```
