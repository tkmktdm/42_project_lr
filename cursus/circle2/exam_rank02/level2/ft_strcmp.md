# ft_strcmp（function）

## 問題文

```
Assignment name  : ft_strcmp
Expected files   : ft_strcmp.c
Allowed functions: None
--------------------------------------------------------------------------------

Reproduce the behavior of the function strcmp (man strcmp).

Your function must be declared as follows:

int	ft_strcmp(char *s1, char *s2);
```

### 日本語訳

関数 strcmp と同じ動きを再現せよ（man strcmp）。

## 解答

`int ft_strcmp(char *s1, char *s2);`

```c
int	ft_strcmp(char *s1, char *s2)
{
	int	i;

	i = 0;
	while (s1[i] && s1[i] == s2[i])
		i++;
	return ((unsigned char)s1[i] - (unsigned char)s2[i]);
}
```
