#include<unistd.h>
int is_sp(char c) {
	return (c == ' ' || c == '\t');
}

int main(int ac, char **av) {
	int i = 0;
	int first = 1;
	if (ac == 2) {
		char *s = av[1];
		while(s[i]) {
			if (is_sp(s[i]))
				i++;
			else {
				if (!first)
					write(1, " ", 1);
				first = 0;
				while(s[i] && !is_sp(s[i])) {
					write(1, &s[i], 1);
					i++;
				}
			}
		}
	}
	write(1, "\n", 1);
	return 0;
}
