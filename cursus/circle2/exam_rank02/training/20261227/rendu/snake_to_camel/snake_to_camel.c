#include<unistd.h>
int main(int ac, char **av) {
	if (ac == 2) {
		int i = 0;
		int bf = 0;
		char *s = av[1];
		while(s[i]) {
			if (s[i] == '_') {
				bf = 1;
				i++;
				continue;
			}
			if (bf == 1) {
				s[i] = s[i] - 32;
				write(1, &s[i], 1);
				bf = 0;
			} else {
				write(1, &s[i], 1);
			}
			i++;
		}
	}
	write(1, "\n", 1);
	return 0;
}
