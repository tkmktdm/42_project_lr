# ft_strrev（function）

## 問題文

```
Assignment name  : ft_strrev
Expected files   : ft_strrev.c
Allowed functions: None
--------------------------------------------------------------------------------

Write a function that reverses a string in place and returns it.

Your function must be declared as follows:

char	*ft_strrev(char *str);
```

### 日本語訳

文字列をその場で（新しく確保せずに）逆順にし、それを返す関数を書け。

## 解答

`char *ft_strrev(char *str);` — その場で反転して str を返す。

```c
char	*ft_strrev(char *str)
{
	int		i;
	int		j;
	char	tmp;

	j = 0;
	while (str[j])
		j++;
	j--;
	i = 0;
	while (i < j)
	{
		tmp = str[i];
		str[i] = str[j];
		str[j] = tmp;
		i++;
		j--;
	}
	return (str);
}
```
