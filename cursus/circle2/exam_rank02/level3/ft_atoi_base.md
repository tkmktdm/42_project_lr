# ft_atoi_base（function）

## 問題文

```
Assignment name  : ft_atoi_base
Expected files   : ft_atoi_base.c
Allowed functions: None
--------------------------------------------------------------------------------

Write a function that converts a string written in a given base (from 2 to 16)
to an int, and returns it.

The digits are "0123456789abcdef". Uppercase letters "ABCDEF" are accepted
too. A '-' sign is only valid as the first character of the string.

Your function must be declared as follows:

int	ft_atoi_base(const char *str, int str_base);
```

### 日本語訳

指定された基数（2〜16）で書かれた文字列を int に変換して返す関数を書け。

数字は "0123456789abcdef"。大文字の "ABCDEF" も受け付ける。
'-' は文字列の先頭にあるときだけ有効。

## 解答

`int ft_atoi_base(const char *str, int str_base);` — 基数 2〜16。数字は `0-9a-f`（大文字の `A-F` も可）。先頭の `-` に対応する。

```c
int	digit_val(char c)
{
	if (c >= '0' && c <= '9')
		return (c - '0');
	if (c >= 'a' && c <= 'f')
		return (c - 'a' + 10);
	if (c >= 'A' && c <= 'F')
		return (c - 'A' + 10);
	return (-1);
}

int	ft_atoi_base(const char *str, int str_base)
{
	int	res;
	int	sign;
	int	d;

	res = 0;
	sign = 1;
	if (*str == '-')
	{
		sign = -1;
		str++;
	}
	while (*str)
	{
		d = digit_val(*str);
		if (d < 0 || d >= str_base)
			break ;
		res = res * str_base + d;
		str++;
	}
	return (res * sign);
}
```
