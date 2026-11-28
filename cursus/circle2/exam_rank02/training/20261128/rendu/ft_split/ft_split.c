#include<stdlib.h>
int is_sep(char c)
{
	return (c == '\t' || c == ' ' || c == '\n');
}
char count_words(char *str)
{
	int i = 0;
	int count = 0;
	while(str[i])
	{
		while(str[i] && is_sep(str[i]))
			i++;
		if (str[i])
			count++;
		while(str[i] && !is_sep(str[i]))
			i++;
	}
	return count;
}
char    **ft_split(char *str)
{
	char **res;
	int i = 0;
	int w = 0;
	int len = 0;
	int k = 0;
	// point
	res = malloc(sizeof(char *) * (count_words(str) + 1));
	if (!res)
		return NULL;
	while(str[i])
	{
		while (str[i] && is_sep(str[i]))
			i++;
		if (!str[i])
			break;
		len = 0;
		while (str[i + len] && !is_sep(str[i + len]))
			len++;
		res[w] = malloc(len+1);
		if (!res[w])
			return NULL;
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
	return res;
}

// int main() {
// 	return 0;
// }

// hello world
// ->hello
// ->world
