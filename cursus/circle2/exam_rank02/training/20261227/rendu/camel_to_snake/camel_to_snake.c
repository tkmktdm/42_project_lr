// int ft_strlen(char *s) {
// 	int i = 0;
// 	while(s[++i]);
// 	return i;
// }
// // mallocが必要になる
// char *is_lower(char *s) {
// 	int len = ft_strlen(s);
// 	// char *re;
// 	s[0] = 'a';
// 	s[1] = 'a';
// 	int i = 0;
// 	// while(s[i]) {
// 	// 	char c = s[i];
// 	// 	if (c >= 'A' && c <= 'Z') {
// 	// 		re[i] = c - 'a';
// 	// 	}
// 	// 	i++;
// 	// }
// 	return s;
// }
// #include<stdio.h>
// int main(int ac, char **av) {
// 	// printf("%d", ft_strlen("HelloWorldAAA"));
// 	printf("%s", is_lower("HelloWorldAAA"));
// 	// int i = 0;
// 	// if (ac == 2) {
// 	// 	char *s = av[1];
// 	// 	while (s[i]) {
// 	// 		i++;
// 	// 	}
// 	// }
// 	// write(1, "\n", 1);
// 	return 0;
// }


// #include<stdlib.h>
// #include<stdio.h>
#include<unistd.h>
int main(int ac, char **av) {
	int i = 0;
	if (ac == 2) {
		char *s = av[1];
		while (s[i]) {
			// printf("%d\n", 'a' - 'A');
			// printf("%c\n", 'A' + 32);
			if (s[i] >= 'A' && s[i] <= 'Z') {
				s[i] = s[i] + 32;
				write(1, "_", 1);
			}
			write(1, &s[i], 1);
			i++;
		}
	}
	write(1, "\n", 1);
	return 0;
}
