#include<unistd.h>
int is_sp(char c) {
	return (c == ' '|| c == '\t');
}
int main(int ac, char **av) {
	int i = 0;
	if (ac == 2) {
		char *s = av[1];
		while(s[i])
			i++;
		i--;
		while(i >= 0 && is_sp(s[i]))
			i--;
		while(i >= 0 && !is_sp(s[i]))
			i--;
		i++;
		while(s[i] && !is_sp(s[i])) {
			write(1, &s[i], 1);
			i++;
		}
	}
	write(1, "\n", 1);
	return 0;
}
