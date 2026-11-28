# ft_strcpy（function）

## 問題文

```
Assignment name  : ft_strcpy
Expected files   : ft_strcpy.c
Allowed functions: None
--------------------------------------------------------------------------------

Reproduce the behavior of the function strcpy (man strcpy).

Your function must be declared as follows:

char	*ft_strcpy(char *s1, char *s2);
```

### 日本語訳

関数 strcpy と同じ動きを再現せよ（man strcpy）。s2 を s1 にコピーし、s1 を返す。

## 解答

`char *ft_strcpy(char *s1, char *s2);` — s2 を s1 にコピーして s1 を返す。

```c
char	*ft_strcpy(char *s1, char *s2)
{
	int	i;

	i = 0;
	while (s2[i])
	{
		s1[i] = s2[i];
		i++;
	}
	s1[i] = '\0';
	return (s1);
}
```
