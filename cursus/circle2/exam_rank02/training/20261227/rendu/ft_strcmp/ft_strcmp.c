int    ft_strcmp(char *s1, char *s2) {
	int i = 0;
	while(s1[i] || s2[i]) {
		if (s1[i] < s2[i])
			return s1[i] - s2[i];
		else if (s1[i] > s2[i])
			return s1[i] - s2[i];
		i++;
	}
	return 0;
}

// #include <string.h>
// #include<stdio.h>
// int main() {
// 	int i = 0;
// 	printf("%d\n", strcmp("a", "a")); // 0
// 	printf("%d\n", strcmp("a", "b")); // -1
// 	printf("%d\n", strcmp("b", "a")); // 1
// 	printf("%d\n", strcmp("abc", "abc")); // 0
// 	printf("%d\n", strcmp("ab", "ac")); // -1
// 	printf("%d\n", strcmp("a", "abc")); // -1
// 	printf("%d\n", strcmp("abc", "a")); // 1
// 	printf("\n");

// 	printf("%d\n", ft_strcmp("a", "a")); // 0
// 	printf("%d\n", ft_strcmp("a", "b")); // -1
// 	printf("%d\n", ft_strcmp("b", "a")); // 1
// 	printf("%d\n", ft_strcmp("abc", "abc")); // 0
// 	printf("%d\n", ft_strcmp("ab", "ac")); // -1
// 	printf("%d\n", ft_strcmp("a", "abc")); // -1
// 	printf("%d\n", ft_strcmp("abc", "a")); // 1
// 	return 0;
// }
