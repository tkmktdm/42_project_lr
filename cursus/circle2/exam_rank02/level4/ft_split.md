# ft_split（function / malloc）

## 問題文

```
Assignment name  : ft_split
Expected files   : ft_split.c
Allowed functions: malloc
--------------------------------------------------------------------------------

Write a function that splits a string into words, and returns them as a
NULL-terminated array of strings.

A word is a part of the string separated by spaces, tabs, newlines, or the
start/end of the string.

Your function must be declared as follows:

char	**ft_split(char *str);
```

### 日本語訳

文字列を単語に分け、最後が NULL の文字列の配列として返す関数を書け。

単語とは、スペース・タブ・改行・文字列の先頭/末尾で区切られた部分のこと。

## 解答

`char **ft_split(char *str);` — スペース・タブ・改行で区切り、最後が NULL の配列を返す。

```c
#include <stdlib.h>

int	is_sep(char c)
{
	return (c == ' ' || c == '\t' || c == '\n');
}

int	count_words(char *str)
{
	int	i;
	int	count;

	i = 0;
	count = 0;
	while (str[i])
	{
		while (str[i] && is_sep(str[i]))
			i++;
		if (str[i])
			count++;
		while (str[i] && !is_sep(str[i]))
			i++;
	}
	return (count);
}

char	**ft_split(char *str)
{
	char	**res;
	int		i;
	int		w;
	int		len;
	int		k;

	res = malloc(sizeof(char *) * (count_words(str) + 1));
	if (!res)
		return (NULL);
	i = 0;
	w = 0;
	while (str[i])
	{
		while (str[i] && is_sep(str[i]))
			i++;
		if (!str[i])
			break ;
		len = 0;
		while (str[i + len] && !is_sep(str[i + len]))
			len++;
		res[w] = malloc(len + 1);
		if (!res[w])
			return (NULL);
		k = 0;
		while (k < len)
		{
			res[w][k] = str[i + k];
			k++;
		}
		res[w][k] = '\0';
		w++;
		i += len;
	}
	res[w] = NULL;
	return (res);
}
```
