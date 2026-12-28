// #include<stdio.h>
#include<unistd.h>
// #include<stdio.h>

int main(int ac, char **av) {
	int i = 0;
	if (ac == 2) {
		char *s = av[1];
		// A 65, Z 90
		// a 97, z 123
		while (s[i]) {
			char c = s[i];
			// printf("%d\n", c);
			// printf("%d\n", 'Z' - c);
			if (c >= 'a' && c <= 'z') {
				int d = 'z' - c;
				// a-> 25
				if (d > 12) {
					// a -> z
					c = 'a' + d;
				} else {
					// z -> a
					c = 'a' + d;
				}
			} else if (c >= 'A' && c <= 'Z') {
				int d = 'Z' - c;
				// a-> 25
				if (d > 12) {
					// a -> z
					c = 'A' + d;
				} else {
					// z -> a
					c = 'A' + d;
				}
			}
			write(1, &c, 1);
			i++;
		}
	}
	write(1, "\n", 1);
	return 0;
}
