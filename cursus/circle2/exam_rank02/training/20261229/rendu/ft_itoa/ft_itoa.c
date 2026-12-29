#include<stdlib.h>

char	*ft_itoa(int nbr) {
	long n = nbr;
	char *res;
	int len = 0;
	if (n <= 0) {
		len++;
	}
	while(n != 0) {
		n = n / 10;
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
		res[0] = '-';
		n = -n;
	}
	while(n != 0) {
		len--;
		res[len] = (n%10) + '0';
		n = n /10;
	}
	return res;
}
















// #include<stdlib.h>

// char	*ft_itoa(int nbr) {
// 	long n = nbr;
// 	int len = 0;
// 	char *res;
// 	// point
// 	if (n <= 0)              // '-' の分、または "0" の1文字分
// 		len++;
// 	while(n != 0) {
// 		n = n /10;
// 		len++;
// 	}
// 	res = malloc(sizeof(char *) * (len + 1));
// 	if (!res)
// 		return NULL;
// 	// point
// 	res[len] = '\0';         // len を減らす前に入れる
// 	n = nbr;
// 	// point
// 	if (n == 0)
// 		res[0] = '0';
// 	if (n < 0) {
// 		res[0] = '-';
// 		n = -n;
// 	}
// 	while (n != 0) {         // 毎回：下がる → 入れる → 割る
// 		len--;
// 		res[len] = ((n%10) + '0');
// 		n = n / 10;
// 	}
// 	return res;
// }

// // 12 -> "12"
