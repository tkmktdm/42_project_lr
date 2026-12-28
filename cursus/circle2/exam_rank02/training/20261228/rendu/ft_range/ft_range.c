#include<stdlib.h>

int     *ft_range(int start, int end) {
	int i = 0;
	int *res;
	int len = end - start + 1;
	if (start > end)
		len = start - end + 1;
	res = malloc(sizeof(int)* len);
	if (!res)
		return NULL;
	while(i<len) {
		res[i] = start;
		if (start < end)
			start++;
		else
			start--;
		i++;
	}
	return res;
}
