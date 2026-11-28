# ft_strlen（function）

## 問題文

```
Assignment name  : ft_strlen
Expected files   : ft_strlen.c
Allowed functions: None
--------------------------------------------------------------------------------

Write a function that returns the length of a string.

Your function must be declared as follows:

int	ft_strlen(char *str);
```

### 日本語訳

文字列の長さを返す関数を書け。

## 解答

`int ft_strlen(char *str);`

```c
int	ft_strlen(char *str)
{
	int	i;

	i = 0;
	while (str[i])
		i++;
	return (i);
}
```
