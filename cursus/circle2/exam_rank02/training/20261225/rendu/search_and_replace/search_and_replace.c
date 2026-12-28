#include<unistd.h>
// #include<stdio.h>

int ft_strlen(char *str) {
	int i = 0;
	while (str[i])
		i++;
	return i;
}

int main(int ac, char **av) {
	int i = 0;
	if (ac == 4) {
		// '文字列' '対象文字列' '置き換え文字列'
		char *c = av[1];
		char *before = av[2];
		char *after = av[3];

		if (ft_strlen(before) == 1 && ft_strlen(after) == 1) {
			while(c[i]) {
				int j = 0;
				int rep_flg = 0;

				while(before[j]) {
					if (c[i] == before[j])
						rep_flg += 1;
					j++;
				}
				if (ft_strlen(before) == rep_flg) {
					j = 0;
					while(before[j]) {
						if (c[i] == before[j])
							c[i] = after[j];
						j++;
					}
				}
				write(1, &c[i], 1);
				i++;
			}
		}
	}
	write(1, "\n", 1);
	return 0;
}
