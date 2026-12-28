#include<stdio.h>
#include<unistd.h>
int ft_strlen(char *str) {
	int i = 0;
	while(str[++i]);
	return i;
}

char    *ft_strrev(char *str) {

	int len = ft_strlen(str);
	int i = 0;
	// char *s;
	if (len == 0)
		return "";
	len -= 1;
	// while(str[len] != '\0') {
	// 	s[i] = str[len];
	// 	len--;
	// 	i++;
	// }

	while(len != i) {
		// write(1, &str[len], 1);
		char tmp = str[i];
		str[i] = str[len];
		str[len] = tmp;
		len--;
		i++;
	}
	// while(len%2 != 0) {
	// 	write(1, &str[i], 1);
	// 	i++;
	// }
	// i = 0;
	// while(str[i]) {
	// 	write(1, &str[i], 1);
	// 	i++;
	// }
	return str;
}

int main () {
	char s[10] = "hello";
	// hello
	// olleh
	ft_strrev(s);
	printf("%s", s);
	return 0;
}
