#include<unistd.h>

int is_sp(char c) {
	return (c == ' ' || c == '\t');
}

int main (int ac, char **av) {
	char *s;
	int i = 0;
	if (ac == 2) {
		s = av[1];
		while(s[i])
			i++;
		i--;
		// spaceさくじょ
		while(i >= 0 && is_sp(s[i]))
			i--;
		// 文字列
		while(i >= 0 && !is_sp(s[i]))
			i--;
		// spaceから1つ進ませる
		i++;
		while(s[i] && !is_sp(s[i])) {
			write(1, &s[i], 1);
			i++;
		}
	}
	write(1, "\n", 1);
	return 0;
}

// #include<unistd.h>

// int is_sp(char c) {
// 	return (c == ' ' || c == '\t');
// }

// int ft_strlen(char *s) {
// 	int i = 0;
// 	while(s[i])
// 		i++;
// 	return i;
// }

// void solve(char *s) {
// 	int i = 0;
// 	int end = 0;
// 	int l = ft_strlen(s);
// 	if (l == 0)
// 		return;
// 	while(s[l-1] || end == 0) {
// 		if (is_sp(s[l]))
// 			l--;
// 		if (end == 0) {
// 			while(s[l] && !is_sp(s[l])) {
// 				l--;
// 			}
// 			end = 1;
// 		}
// 		l--;
// 	}
// 	while(s[l] && !is_sp(s[l])) {
// 		write(1, &s[l], 1);
// 	}
// }

// int main (int ac, char **av) {
// 	if (ac == 2) {
// 		solve(av[1])
// 	}
// 	write(1, "\n", 1);
// 	return 0;
// }
