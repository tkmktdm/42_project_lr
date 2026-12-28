#include<unistd.h>
// #include<stdio.h>

int main(int ac, char **av) {
	int i = 0;

	if (ac == 2) {
		while(av[1][i]) {
			// printf("%d", av[1][i] - 'A'+1);
			// printf("%c", av[1][i]);
			int count = 0;
			// printf("%c", av[1][i]);
			if (av[1][i] >= 'a' && av[1][i] <= 'z') {
				// printf("%d", av[1][i] - 'a'+1);
				count = av[1][i] - 'a'+1;
			} else if (av[1][i] >= 'A' && av[1][i] <= 'Z') {
				// printf("%d", av[1][i] - 'A'+1);
				count = av[1][i] - 'A'+1;
			} else {
				count = 0;
				write(1, &av[1][i], 1);
			}
			// printf("%d", count);
			while (count != 0) {
				write(1, &av[1][i], 1);
				count--;
			}
			i++;
		}
	}
	write(1, "\n", 1);
	return 0;
}
