#include<stdlib.h>

char	*ft_itoa(int nbr) {
	long n = nbr;
	int len = 0;
	char *res;
	if (n <= 0) {
		len++;
	}
	while(n != 0) {
		n = n/10;
		len++;
	}
	res = malloc(sizeof(char *) * (len + 1));
	if (!res)
		return NULL;
	res[len] = '\0';
	n = nbr;
	if (n == 0)
		res[0] = '0';
	if (n < 0) {
		n = -n;
		res[0] = '-';
	}
	while (n != 0) {
		len--;
		res[len] = (n%10) + '0';
		n = n/10;
	}
	return res;
}
