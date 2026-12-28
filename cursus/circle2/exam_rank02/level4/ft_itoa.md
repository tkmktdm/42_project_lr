# ft_itoa（function / malloc）

## 問題文

```
Assignment name  : ft_itoa
Expected files   : ft_itoa.c
Allowed functions: malloc
--------------------------------------------------------------------------------

Write a function that converts an int to a newly allocated string, and
returns it.

Your function must be declared as follows:

char	*ft_itoa(int nbr);
```

### 日本語訳

int を、malloc で確保した新しい文字列に変換して返す関数を書け。（INT_MIN も渡されると考えておく）

## 解答

`char *ft_itoa(int nbr);` — **INT_MIN（-2147483648）でも正しく動くこと**。

```c
#include <stdlib.h>

char	*ft_itoa(int nbr)
{
	long n = nbr;
	int len = 0;
	char *res;

	if (n <= 0)
		len = 1;
	while (n != 0)
	{
		n = n / 10;
		len++;
	}
	res = malloc(len + 1);
	if (!res)
		return (NULL);
	res[len] = '\0';
	n = nbr;
	if (n == 0)
		res[0] = '0';
	if (n < 0)
	{
		res[0] = '-';
		n = -n;
	}
	while (n > 0)
	{
		len--;
		res[len] = n % 10 + '0';
		n = n / 10;
	}
	return (res);
}
```

`long` に入れてから符号を反転するので、INT_MIN でもオーバーフローしない。

## 解説

**考え方：** 長さを数える → malloc → **後ろの桁から**入れる。

`-42` のとき（長さは「-」と2桁で3）：

| すること | n | 中身 |
|---|---|---|
| 終わりの印を入れる | -42 | `[ ][ ][ ][\0]` |
| `-` を入れて、n をプラスにする | 42 | `[-][ ][ ][\0]` |
| 42 % 10 = 2 を後ろに入れる | 4 | `[-][ ][2][\0]` |
| 4 % 10 = 4 をその前に入れる | 0 | `[-][4][2][\0]` |

**なんで？**

- **後ろから入れるのは？** `n % 10` で取れるのは、いちばん下の桁だから
- **`if (n <= 0) len = 1;` は？** マイナスなら `-` の分、0 なら `0` の1文字の分。0 は while に入らないので先に数えておく
- **`long` は？** int の最小値 -2147483648 をプラスにすると、int には入らないから
- **`n = nbr;` をもう一度書くのは？** 長さを数えたときに n が 0 になっているから
