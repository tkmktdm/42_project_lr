# ft_atoi（function）

## 問題文

```
Assignment name  : ft_atoi
Expected files   : ft_atoi.c
Allowed functions: None
--------------------------------------------------------------------------------

Write a function that converts a string to an int and returns it.
It must behave like the standard function atoi (man atoi).

Your function must be declared as follows:

int	ft_atoi(const char *str);
```

### 日本語訳

文字列を int に変換して返す関数を書け。
標準関数 atoi と同じ動きにすること（man atoi）。

## 解答

`int ft_atoi(const char *str);` — 標準の atoi と同じ動き（先頭の空白、符号1つ、数字）。

```c
int	ft_atoi(const char *str)
{
	int	sign;
	int	res;

	sign = 1;
	res = 0;
	while (*str == ' ' || (*str >= 9 && *str <= 13))
		str++;
	if (*str == '-' || *str == '+')
	{
		if (*str == '-')
			sign = -1;
		str++;
	}
	while (*str >= '0' && *str <= '9')
	{
		res = res * 10 + (*str - '0');
		str++;
	}
	return (res * sign);
}
```
