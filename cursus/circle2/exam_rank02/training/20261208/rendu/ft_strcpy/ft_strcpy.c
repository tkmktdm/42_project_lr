char    *ft_strcpy(char *s1, char *s2) {
    int i = 0;
    while (s2[i]) {
        s1[i] = s2[i];
        i++;
    }
    s1[i] = '\0';
    return s1;
}
// #include <string.h>
// #include<stdio.h>
// int main () {
//     char t1[10] = "hello";
//     char t2[6] = "hi";
//     char *c1 = strcpy(t1, t2);
//     char *c2 = ft_strcpy(t1, t2);
//     printf("1: %s\n", c1);
//     printf("2: %s\n", c2);
//     return 0;
// }


// // test用NGのやつ
// char    *ft_strcpy(char *s1, char *s2) {
//     int i = 0;
//     while (s1[i]) {
//         s1[i] = s2[i];
//         i++;
//     }
//     return s1;
// }
// #include <string.h>
// #include<stdio.h>
// int main () {
//     char a[10] = "ab";
//     char b[10] = "ab";
//     printf("1: %s\n", strcpy(a, "hello"));
//     printf("2: %s\n", ft_strcpy(b, "hello"));
//     return 0;
// }