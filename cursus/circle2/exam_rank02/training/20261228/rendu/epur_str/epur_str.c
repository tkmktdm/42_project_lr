#include<unistd.h>

int is_sp(char c) {
	return (c == ' ' || c == '\t');
}

void solve(char *s) {
	int i = 0;
	int first = 1;
	while(s[i]) {
		if (is_sp(s[i]))
			i++;
		else {
			if (!first) {
				write(1, " ", 1);
			}
			first = 0;
			while(s[i] && !is_sp(s[i])) {
				write(1, &s[i], 1);
				i++;
			}
		}
	}
}

int main(int ac, char **av) {
	if (ac == 2) {
		solve(av[1]);
	}
	write(1, "\n", 1);
	return 0;
}


// #include<unistd.h>

// int is_sp(char c) {
// 	if (c == ' ' || c == '\t')
// 		return 1;
// 	return 0;
// }

// void solve(char *s) {
// 	int i = 0;
// 	int first = 1;
// 	while(s[i]) {
// 		if (is_sp(s[i]))
// 			i++;
// 		while(s[i] && !is_sp(s[i])) {
// 			if (!first) {
// 				write(1, " ", 1);
// 				first = 1;
// 			}
// 			write(1, &s[i], 1);
// 			i++;
// 			first = 0;
// 		}
// 	}
// }

// int main(int ac, char **av) {
// 	if (ac == 2) {
// 		solve(av[1]);
// 	}
// 	write(1, "\n", 1);
// 	return 0;
// }
