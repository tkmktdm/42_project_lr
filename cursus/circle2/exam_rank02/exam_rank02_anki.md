# Exam Rank 02 暗記用（書き方を1つにそろえた版）

元の `level1/`〜`level4/` の解答を、同じ動きのまま同じ書き方に直したもの。全57問。

## そろえた書き方

- 文字は必ず `s[i]` で見る（`*s` や `s++` は使わない）
- 進めるのは必ず単独の行で `i++;`（`write(1, &s[i++], 1)` のように混ぜない）
- 変数は宣言と同時に入れる（`int i = 0;`）
- program 問題は、中身を `solve` に書く。`main` は毎回同じ

## 先に覚える部品

各問題の「部品」に書いてあるものは、コードの上（main は下）に自分で書き足す。

**提出するときは、部品も全部1つのファイルに書く。**

### main1（引数1個。一番よく使う）

```c
int	main(int ac, char **av)
{
	if (ac == 2)
		solve(av[1]);
	write(1, "\n", 1);
	return (0);
}
```

### main2（引数2個）

```c
int	main(int ac, char **av)
{
	if (ac == 3)
		solve(av[1], av[2]);
	write(1, "\n", 1);
	return (0);
}
```

### main3（引数が何個でも。capitalizer の2問だけ）

```c
int	main(int ac, char **av)
{
	int i = 1;

	if (ac == 1)
		write(1, "\n", 1);
	while (i < ac)
	{
		solve(av[i]);
		write(1, "\n", 1);
		i++;
	}
	return (0);
}
```

### is_sp（空白かタブか）

```c
int	is_sp(char c)
{
	return (c == ' ' || c == '\t');
}
```

### put_nbr（数字を出す）

```c
void	put_nbr(int n)
{
	char c;

	if (n >= 10)
		put_nbr(n / 10);
	c = n % 10 + '0';
	write(1, &c, 1);
}
```

### ft_atoi（文字を数字にする）

「5. 数字」の ft_atoi と同じもの。

---

## 1. 文字列を1文字ずつ見る

> 形は全部これ：`i = 0; while (s[i]) { 何かする; i++; }`

### ft_strlen（Level 1）

数えて返すだけ

```c
int	ft_strlen(char *str)
{
	int i = 0;

	while (str[i])
		i++;
	return (i);
}
```

### ft_putstr（Level 1）

include: unistd.h

```c
void	ft_putstr(char *str)
{
	int i = 0;

	while (str[i])
	{
		write(1, &str[i], 1);
		i++;
	}
}
```

### ft_strcpy（Level 1）

止める条件は**コピー元の s2**。最後に `\0`

```c
char	*ft_strcpy(char *s1, char *s2)
{
	int i = 0;

	while (s2[i])
	{
		s1[i] = s2[i];
		i++;
	}
	s1[i] = '\0';
	return (s1);
}
```

### ft_strdup（Level 2）

数える → malloc(長さ+1) → ft_strcpy と同じコピー

include: stdlib.h

```c
char	*ft_strdup(char *src)
{
	int i = 0;
	char *res;

	while (src[i])
		i++;
	res = malloc(i + 1);
	if (!res)
		return (NULL);
	i = 0;
	while (src[i])
	{
		res[i] = src[i];
		i++;
	}
	res[i] = '\0';
	return (res);
}
```

### rev_print（Level 1）

最後まで進む → 戻りながら出す

include: unistd.h ／ 部品: **main1**

```c
void	solve(char *s)
{
	int i = 0;

	while (s[i])
		i++;
	i--;
	while (i >= 0)
	{
		write(1, &s[i], 1);
		i--;
	}
}
```

### ft_strrev（Level 2）

両端から入れ替えて真ん中で止める

```c
char	*ft_strrev(char *str)
{
	int i = 0;
	int j = 0;
	char tmp;

	while (str[j])
		j++;
	j--;
	while (i < j)
	{
		tmp = str[i];
		str[i] = str[j];
		str[j] = tmp;
		i++;
		j--;
	}
	return (str);
}
```

## 2. 1文字ずつ変えて出す

> 形は全部これ：`c = s[i];` → **if で c を変える** → `write(1, &c, 1);` → `i++;`

> 1つ目の ulstr を覚えたら、次の3問は if の中の2行が違うだけ。

### ulstr（Level 1）

小文字→大文字は `-32`、逆は `+32`

include: unistd.h ／ 部品: **main1**

```c
void	solve(char *s)
{
	int i = 0;
	char c;

	while (s[i])
	{
		c = s[i];
		if (c >= 'a' && c <= 'z')
			c = c - 32;
		else if (c >= 'A' && c <= 'Z')
			c = c + 32;
		write(1, &c, 1);
		i++;
	}
}
```

### rot_13（Level 1）

変えるのは2行：`(c - 'a' + 13) % 26 + 'a'`

include: unistd.h ／ 部品: **main1**

```c
void	solve(char *s)
{
	int i = 0;
	char c;

	while (s[i])
	{
		c = s[i];
		if (c >= 'a' && c <= 'z')
			c = (c - 'a' + 13) % 26 + 'a';
		else if (c >= 'A' && c <= 'Z')
			c = (c - 'A' + 13) % 26 + 'A';
		write(1, &c, 1);
		i++;
	}
}
```

### rotone（Level 1）

rot_13 の 13 を 1 にするだけ

include: unistd.h ／ 部品: **main1**

```c
void	solve(char *s)
{
	int i = 0;
	char c;

	while (s[i])
	{
		c = s[i];
		if (c >= 'a' && c <= 'z')
			c = (c - 'a' + 1) % 26 + 'a';
		else if (c >= 'A' && c <= 'Z')
			c = (c - 'A' + 1) % 26 + 'A';
		write(1, &c, 1);
		i++;
	}
}
```

### alpha_mirror（Level 2）

変えるのは2行：`'a' + 'z' - c`

include: unistd.h ／ 部品: **main1**

```c
void	solve(char *s)
{
	int i = 0;
	char c;

	while (s[i])
	{
		c = s[i];
		if (c >= 'a' && c <= 'z')
			c = 'a' + 'z' - c;
		else if (c >= 'A' && c <= 'Z')
			c = 'A' + 'Z' - c;
		write(1, &c, 1);
		i++;
	}
}
```

### camel_to_snake（Level 2）

大文字なら先に `_` を出して小文字にする

include: unistd.h ／ 部品: **main1**

```c
void	solve(char *s)
{
	int i = 0;
	char c;

	while (s[i])
	{
		c = s[i];
		if (c >= 'A' && c <= 'Z')
		{
			write(1, "_", 1);
			c = c + 32;
		}
		write(1, &c, 1);
		i++;
	}
}
```

### snake_to_camel（Level 2）

`_` は出さない。`_` の次の文字を大文字にする

include: unistd.h ／ 部品: **main1**

```c
void	solve(char *s)
{
	int i = 0;
	char c;

	while (s[i])
	{
		c = s[i];
		if (i > 0 && s[i - 1] == '_' && c >= 'a' && c <= 'z')
			c = c - 32;
		if (c != '_')
			write(1, &c, 1);
		i++;
	}
}
```

### repeat_alpha（Level 1）

n 回出す。a は1回、b は2回、記号は1回

include: unistd.h ／ 部品: **main1**

```c
void	solve(char *s)
{
	int i = 0;
	int n;

	while (s[i])
	{
		n = 1;
		if (s[i] >= 'a' && s[i] <= 'z')
			n = s[i] - 'a' + 1;
		else if (s[i] >= 'A' && s[i] <= 'Z')
			n = s[i] - 'A' + 1;
		while (n > 0)
		{
			write(1, &s[i], 1);
			n--;
		}
		i++;
	}
}
```

### search_and_replace（Level 1）

引数が3つなので main だけ特別。2つ目と3つ目が1文字かを見る

include: unistd.h

```c
void	solve(char *s, char a, char b)
{
	int i = 0;

	while (s[i])
	{
		if (s[i] == a)
			write(1, &b, 1);
		else
			write(1, &s[i], 1);
		i++;
	}
}

int	main(int ac, char **av)
{
	if (ac == 4 && av[2][0] && !av[2][1] && av[3][0] && !av[3][1])
		solve(av[1], av[2][0], av[3][0]);
	write(1, "\n", 1);
	return (0);
}
```

### str_capitalizer（Level 3）

全部小文字にしてから、**前が空白（か先頭）**なら大文字

include: unistd.h ／ 部品: **is_sp**、**main3**

```c
void	solve(char *s)
{
	int i = 0;
	char c;

	while (s[i])
	{
		c = s[i];
		if (c >= 'A' && c <= 'Z')
			c = c + 32;
		if (c >= 'a' && c <= 'z' && (i == 0 || is_sp(s[i - 1])))
			c = c - 32;
		write(1, &c, 1);
		i++;
	}
}
```

### rstr_capitalizer（Level 3）

上と1行違うだけ。**次が空白（か最後）**なら大文字

include: unistd.h ／ 部品: **is_sp**、**main3**

```c
void	solve(char *s)
{
	int i = 0;
	char c;

	while (s[i])
	{
		c = s[i];
		if (c >= 'A' && c <= 'Z')
			c = c + 32;
		if (c >= 'a' && c <= 'z' && (s[i + 1] == '\0' || is_sp(s[i + 1])))
			c = c - 32;
		write(1, &c, 1);
		i++;
	}
}
```

## 3. 単語を扱う

> 形は全部これ：**空白なら i++、空白でなければ単語を最後まで処理する**

### first_word（Level 1）

空白を飛ばす → 単語を出す

include: unistd.h ／ 部品: **is_sp**、**main1**

```c
void	solve(char *s)
{
	int i = 0;

	while (is_sp(s[i]))
		i++;
	while (s[i] && !is_sp(s[i]))
	{
		write(1, &s[i], 1);
		i++;
	}
}
```

### last_word（Level 2）

後ろから空白を飛ばす → 単語の頭まで戻る → 出す

include: unistd.h ／ 部品: **is_sp**、**main1**

```c
void	solve(char *s)
{
	int i = 0;

	while (s[i])
		i++;
	i--;
	while (i >= 0 && is_sp(s[i]))
		i--;
	while (i >= 0 && !is_sp(s[i]))
		i--;
	i++;
	while (s[i] && !is_sp(s[i]))
	{
		write(1, &s[i], 1);
		i++;
	}
}
```

### epur_str（Level 3）

2個目の単語からは、出す前に空白1個

include: unistd.h ／ 部品: **is_sp**、**main1**

```c
void	solve(char *s)
{
	int i = 0;
	int first = 1;

	while (s[i])
	{
		if (is_sp(s[i]))
			i++;
		else
		{
			if (!first)
				write(1, " ", 1);
			first = 0;
			while (s[i] && !is_sp(s[i]))
			{
				write(1, &s[i], 1);
				i++;
			}
		}
	}
}
```

### expand_str（Level 3）

epur_str の空白を3個にするだけ

include: unistd.h ／ 部品: **is_sp**、**main1**

```c
void	solve(char *s)
{
	int i = 0;
	int first = 1;

	while (s[i])
	{
		if (is_sp(s[i]))
			i++;
		else
		{
			if (!first)
				write(1, "   ", 3);
			first = 0;
			while (s[i] && !is_sp(s[i]))
			{
				write(1, &s[i], 1);
				i++;
			}
		}
	}
}
```

### rev_wstr（Level 4）

epur_str を後ろから。単語の頭まで戻ってから出す

include: unistd.h ／ 部品: **is_sp**、**main1**

```c
void	put_word(char *s, int i)
{
	while (s[i] && !is_sp(s[i]))
	{
		write(1, &s[i], 1);
		i++;
	}
}

void	solve(char *s)
{
	int i = 0;
	int first = 1;

	while (s[i])
		i++;
	i--;
	while (i >= 0)
	{
		if (is_sp(s[i]))
			i--;
		else
		{
			if (!first)
				write(1, " ", 1);
			first = 0;
			while (i >= 0 && !is_sp(s[i]))
				i--;
			put_word(s, i + 1);
		}
	}
}
```

### rostring（Level 4）

2個目以降を「単語＋空白」で出す → 最後に1個目。引数は1個**以上**なら OK

include: unistd.h ／ 部品: **is_sp**

```c
void	put_word(char *s, int i)
{
	while (s[i] && !is_sp(s[i]))
	{
		write(1, &s[i], 1);
		i++;
	}
}

void	solve(char *s)
{
	int i = 0;
	int start;

	while (is_sp(s[i]))
		i++;
	start = i;
	while (s[i] && !is_sp(s[i]))
		i++;
	while (s[i])
	{
		if (is_sp(s[i]))
			i++;
		else
		{
			put_word(s, i);
			write(1, " ", 1);
			while (s[i] && !is_sp(s[i]))
				i++;
		}
	}
	put_word(s, start);
}

int	main(int ac, char **av)
{
	if (ac >= 2)
		solve(av[1]);
	write(1, "\n", 1);
	return (0);
}
```

### ft_split（Level 4）

3つの関数に分ける。数える／1単語をコピー／並べる。ここの is_sp は `\n` も入れる

include: stdlib.h

```c
int	is_sp(char c)
{
	return (c == ' ' || c == '\t' || c == '\n');
}

int	count_words(char *str)
{
	int i = 0;
	int n = 0;

	while (str[i])
	{
		if (is_sp(str[i]))
			i++;
		else
		{
			n++;
			while (str[i] && !is_sp(str[i]))
				i++;
		}
	}
	return (n);
}

char	*dup_word(char *s)
{
	int i = 0;
	char *res;

	while (s[i] && !is_sp(s[i]))
		i++;
	res = malloc(i + 1);
	if (!res)
		return (NULL);
	i = 0;
	while (s[i] && !is_sp(s[i]))
	{
		res[i] = s[i];
		i++;
	}
	res[i] = '\0';
	return (res);
}

char	**ft_split(char *str)
{
	int i = 0;
	int w = 0;
	char **res;

	res = malloc(sizeof(char *) * (count_words(str) + 1));
	if (!res)
		return (NULL);
	while (str[i])
	{
		if (is_sp(str[i]))
			i++;
		else
		{
			res[w] = dup_word(&str[i]);
			w++;
			while (str[i] && !is_sp(str[i]))
				i++;
		}
	}
	res[w] = NULL;
	return (res);
}
```

## 4. 文字列を2つ比べる

### ft_strcmp（Level 2）

同じ間だけ進む → 止まった所の差を返す

```c
int	ft_strcmp(char *s1, char *s2)
{
	int i = 0;

	while (s1[i] && s1[i] == s2[i])
		i++;
	return ((unsigned char)s1[i] - (unsigned char)s2[i]);
}
```

### wdmatch（Level 2）

j は毎回進む。i は一致したときだけ進む。i が最後まで行けば成功

include: unistd.h ／ 部品: **main2**

```c
void	solve(char *s1, char *s2)
{
	int i = 0;
	int j = 0;

	while (s1[i] && s2[j])
	{
		if (s1[i] == s2[j])
			i++;
		j++;
	}
	if (s1[i] == '\0')
		write(1, s1, i);
}
```

### hidenp（Level 3）

wdmatch と同じ。最後に出すものが 1 か 0

include: unistd.h ／ 部品: **main2**

```c
void	solve(char *s1, char *s2)
{
	int i = 0;
	int j = 0;

	while (s1[i] && s2[j])
	{
		if (s1[i] == s2[j])
			i++;
		j++;
	}
	if (s1[i] == '\0')
		write(1, "1", 1);
	else
		write(1, "0", 1);
}
```

### union（Level 2）

`seen[c]` に「もう出した」を記録する表。c は必ず `unsigned char`

include: unistd.h

```c
void	solve(char *s, int *seen)
{
	int i = 0;
	unsigned char c;

	while (s[i])
	{
		c = s[i];
		if (seen[c] == 0)
		{
			write(1, &c, 1);
			seen[c] = 1;
		}
		i++;
	}
}

int	main(int ac, char **av)
{
	int seen[256] = {0};

	if (ac == 3)
	{
		solve(av[1], seen);
		solve(av[2], seen);
	}
	write(1, "\n", 1);
	return (0);
}
```

### inter（Level 2）

s2 の文字に印 → s1 を見て印があれば出す → **印を消す**（重複防止）

include: unistd.h ／ 部品: **main2**

```c
void	solve(char *s1, char *s2)
{
	int in_s2[256] = {0};
	int i = 0;
	unsigned char c;

	while (s2[i])
	{
		c = s2[i];
		in_s2[c] = 1;
		i++;
	}
	i = 0;
	while (s1[i])
	{
		c = s1[i];
		if (in_s2[c] == 1)
		{
			write(1, &c, 1);
			in_s2[c] = 0;
		}
		i++;
	}
}
```

### ft_strcspn（Level 2）

has で「入っているか」を調べる。**入っていない間**進む

include: stddef.h

```c
int	has(const char *set, char c)
{
	int i = 0;

	while (set[i])
	{
		if (set[i] == c)
			return (1);
		i++;
	}
	return (0);
}

size_t	ft_strcspn(const char *s, const char *reject)
{
	size_t i = 0;

	while (s[i] && !has(reject, s[i]))
		i++;
	return (i);
}
```

### ft_strspn（Level 2）

ft_strcspn の `!` を取るだけ。**入っている間**進む

include: stddef.h

```c
int	has(const char *set, char c)
{
	int i = 0;

	while (set[i])
	{
		if (set[i] == c)
			return (1);
		i++;
	}
	return (0);
}

size_t	ft_strspn(const char *s, const char *accept)
{
	size_t i = 0;

	while (s[i] && has(accept, s[i]))
		i++;
	return (i);
}
```

### ft_strpbrk（Level 2）

ft_strcspn と同じ動き。返すのが長さではなく場所（なければ NULL）

include: stddef.h

```c
int	has(const char *set, char c)
{
	int i = 0;

	while (set[i])
	{
		if (set[i] == c)
			return (1);
		i++;
	}
	return (0);
}

char	*ft_strpbrk(const char *s1, const char *s2)
{
	int i = 0;

	while (s1[i] && !has(s2, s1[i]))
		i++;
	if (s1[i] == '\0')
		return (NULL);
	return ((char *)&s1[i]);
}
```

## 5. 数字

> 数字を出すのは put_nbr、文字を数字にするのは ft_atoi。この2つを先に覚える。

### ft_atoi（Level 2）

空白を飛ばす → 符号 → `res * 10 + 数字`

```c
int	ft_atoi(const char *str)
{
	int i = 0;
	int sign = 1;
	int res = 0;

	while (str[i] == ' ' || (str[i] >= 9 && str[i] <= 13))
		i++;
	if (str[i] == '-' || str[i] == '+')
	{
		if (str[i] == '-')
			sign = -1;
		i++;
	}
	while (str[i] >= '0' && str[i] <= '9')
	{
		res = res * 10 + (str[i] - '0');
		i++;
	}
	return (res * sign);
}
```

### ft_atoi_base（Level 3）

10 の所が base になっただけ。1文字→数字は val に分ける

```c
int	val(char c)
{
	if (c >= '0' && c <= '9')
		return (c - '0');
	if (c >= 'a' && c <= 'f')
		return (c - 'a' + 10);
	if (c >= 'A' && c <= 'F')
		return (c - 'A' + 10);
	return (99);
}

int	ft_atoi_base(const char *str, int str_base)
{
	int i = 0;
	int sign = 1;
	int res = 0;

	if (str[i] == '-')
	{
		sign = -1;
		i++;
	}
	while (val(str[i]) < str_base)
	{
		res = res * str_base + val(str[i]);
		i++;
	}
	return (res * sign);
}
```

### fizzbuzz（Level 1）

15 の判定を必ず最初に書く

include: unistd.h ／ 部品: **put_nbr**

```c
int	main(void)
{
	int i = 1;

	while (i <= 100)
	{
		if (i % 15 == 0)
			write(1, "fizzbuzz", 8);
		else if (i % 3 == 0)
			write(1, "fizz", 4);
		else if (i % 5 == 0)
			write(1, "buzz", 4);
		else
			put_nbr(i);
		write(1, "\n", 1);
		i++;
	}
	return (0);
}
```

### paramsum（Level 3）

`(void)av;` を忘れるとコンパイルエラー

include: unistd.h ／ 部品: **put_nbr**

```c
int	main(int ac, char **av)
{
	(void)av;
	put_nbr(ac - 1);
	write(1, "\n", 1);
	return (0);
}
```

### tab_mult（Level 3）

改行は**間**に入れる（最後の改行は main が出す）

include: unistd.h ／ 部品: **put_nbr**、**ft_atoi**、**main1**

```c
void	solve(char *s)
{
	int n = ft_atoi(s);
	int i = 1;

	while (i <= 9)
	{
		put_nbr(i);
		write(1, " x ", 3);
		put_nbr(n);
		write(1, " = ", 3);
		put_nbr(i * n);
		if (i < 9)
			write(1, "\n", 1);
		i++;
	}
}
```

### print_hex（Level 3）

put_nbr の 10 を 16 にして、文字は表から取る

include: unistd.h ／ 部品: **ft_atoi**、**main1**

```c
void	put_hex(int n)
{
	char *hex = "0123456789abcdef";

	if (n >= 16)
		put_hex(n / 16);
	write(1, &hex[n % 16], 1);
}

void	solve(char *s)
{
	put_hex(ft_atoi(s));
}
```

### add_prime_sum（Level 3）

引数が違うときは改行だけでなく **0 と改行**

include: unistd.h ／ 部品: **put_nbr**、**ft_atoi**

```c
int	is_prime(int n)
{
	int i = 2;

	if (n < 2)
		return (0);
	while (i <= n / i)
	{
		if (n % i == 0)
			return (0);
		i++;
	}
	return (1);
}

int	main(int ac, char **av)
{
	int n = 0;
	int sum = 0;

	if (ac == 2)
		n = ft_atoi(av[1]);
	while (n > 0)
	{
		if (is_prime(n))
			sum = sum + n;
		n--;
	}
	put_nbr(sum);
	write(1, "\n", 1);
	return (0);
}
```

### do_op（Level 2）

printf と atoi が使える。計算の記号は `av[2][0]`

include: stdio.h と stdlib.h

```c
int	main(int ac, char **av)
{
	int a;
	int b;

	if (ac == 4)
	{
		a = atoi(av[1]);
		b = atoi(av[3]);
		if (av[2][0] == '+')
			printf("%d", a + b);
		if (av[2][0] == '-')
			printf("%d", a - b);
		if (av[2][0] == '*')
			printf("%d", a * b);
		if (av[2][0] == '/')
			printf("%d", a / b);
		if (av[2][0] == '%')
			printf("%d", a % b);
	}
	printf("\n");
	return (0);
}
```

### pgcd（Level 3）

最大公約数。「割った余り」と入れ替え続け、余りが 0 になったら a が答え

include: stdio.h と stdlib.h

```c
int	main(int ac, char **av)
{
	int a;
	int b;
	int tmp;

	if (ac == 3)
	{
		a = atoi(av[1]);
		b = atoi(av[2]);
		while (b != 0)
		{
			tmp = a % b;
			a = b;
			b = tmp;
		}
		printf("%d", a);
	}
	printf("\n");
	return (0);
}
```

### lcm（Level 3）

while の中は pgcd と同じ。答えは `元の a / 最大公約数 * 元の b`

```c
unsigned int	lcm(unsigned int a, unsigned int b)
{
	unsigned int x = a;
	unsigned int y = b;
	unsigned int tmp;

	if (a == 0 || b == 0)
		return (0);
	while (y != 0)
	{
		tmp = x % y;
		x = y;
		y = tmp;
	}
	return (a / x * b);
}
```

### fprime（Level 4）

割れたら出して割る。割れなければ p++。1 だけ特別

include: stdio.h と stdlib.h

```c
int	main(int ac, char **av)
{
	int n;
	int p = 2;

	if (ac == 2)
	{
		n = atoi(av[1]);
		if (n == 1)
			printf("1");
		while (n > 1)
		{
			if (n % p == 0)
			{
				printf("%d", p);
				n = n / p;
				if (n > 1)
					printf("*");
			}
			else
				p++;
		}
	}
	printf("\n");
	return (0);
}
```

### ft_itoa（Level 4）

桁を数える → 後ろから入れる。`long` にするのは INT_MIN のため

include: stdlib.h

```c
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

## 6. int の配列

### ft_swap（Level 1）

```c
void	ft_swap(int *a, int *b)
{
	int tmp = *a;

	*a = *b;
	*b = tmp;
}
```

### max（Level 2）

空（len が 0）なら 0

```c
int	max(int *tab, unsigned int len)
{
	unsigned int i = 0;
	int res;

	if (len == 0)
		return (0);
	res = tab[0];
	while (i < len)
	{
		if (tab[i] > res)
			res = tab[i];
		i++;
	}
	return (res);
}
```

### sort_int_tab（Level 4）

隣が逆なら入れ替えて**最初に戻る**。並んでいれば進む

```c
void	sort_int_tab(int *tab, unsigned int size)
{
	unsigned int i = 0;
	int tmp;

	while (i + 1 < size)
	{
		if (tab[i] > tab[i + 1])
		{
			tmp = tab[i];
			tab[i] = tab[i + 1];
			tab[i + 1] = tmp;
			i = 0;
		}
		else
			i++;
	}
}
```

### ft_range（Level 3）

start から end へ1ずつ近づける

include: stdlib.h

```c
int	*ft_range(int start, int end)
{
	int i = 0;
	int len = end - start + 1;
	int *res;

	if (start > end)
		len = start - end + 1;
	res = malloc(sizeof(int) * len);
	if (!res)
		return (NULL);
	while (i < len)
	{
		res[i] = start;
		if (start < end)
			start++;
		else
			start--;
		i++;
	}
	return (res);
}
```

### ft_rrange（Level 3）

ft_range の while の中の start と end を入れ替えただけ

include: stdlib.h

```c
int	*ft_rrange(int start, int end)
{
	int i = 0;
	int len = end - start + 1;
	int *res;

	if (start > end)
		len = start - end + 1;
	res = malloc(sizeof(int) * len);
	if (!res)
		return (NULL);
	while (i < len)
	{
		res[i] = end;
		if (end < start)
			end++;
		else
			end--;
		i++;
	}
	return (res);
}
```

## 7. ビット

### print_bits（Level 2）

7番から0番へ。`(octet >> i) & 1` で i 番のビット

include: unistd.h

```c
void	print_bits(unsigned char octet)
{
	int i = 7;

	while (i >= 0)
	{
		if ((octet >> i) & 1)
			write(1, "1", 1);
		else
			write(1, "0", 1);
		i--;
	}
}
```

### reverse_bits（Level 2）

10進の `res * 10 + 数字` の2進版。8回くり返す

```c
unsigned char	reverse_bits(unsigned char octet)
{
	int i = 0;
	unsigned char res = 0;

	while (i < 8)
	{
		res = res * 2 + octet % 2;
		octet = octet / 2;
		i++;
	}
	return (res);
}
```

### swap_bits（Level 2）

1行を丸暗記

```c
unsigned char	swap_bits(unsigned char octet)
{
	return ((octet >> 4) | (octet << 4));
}
```

### is_power_of_2（Level 2）

2で割れる間は割る。最後に1なら OK

```c
int	is_power_of_2(unsigned int n)
{
	if (n == 0)
		return (0);
	while (n % 2 == 0)
		n = n / 2;
	return (n == 1);
}
```

## 8. リスト

> 形は全部これ：`while (list) { 何かする; list = list->next; }`

### ft_list_size（Level 3）

include: "ft_list.h"

```c
int	ft_list_size(t_list *begin_list)
{
	int n = 0;

	while (begin_list)
	{
		n++;
		begin_list = begin_list->next;
	}
	return (n);
}
```

### ft_list_foreach（Level 4）

n++ の所が `f(data)` になっただけ

include: "ft_list.h"

```c
void	ft_list_foreach(t_list *begin_list, void (*f)(void *))
{
	while (begin_list)
	{
		f(begin_list->data);
		begin_list = begin_list->next;
	}
}
```

### sort_list（Level 4）

sort_int_tab と同じ形。`cmp` が 0 なら順番が逆。構造体は自分で書く

```c
typedef struct s_list	t_list;

struct s_list
{
	int data;
	t_list *next;
};

t_list	*sort_list(t_list *lst, int (*cmp)(int, int))
{
	t_list *cur = lst;
	int tmp;

	while (cur && cur->next)
	{
		if (cmp(cur->data, cur->next->data) == 0)
		{
			tmp = cur->data;
			cur->data = cur->next->data;
			cur->next->data = tmp;
			cur = lst;
		}
		else
			cur = cur->next;
	}
	return (lst);
}
```

### ft_list_remove_if（Level 4）

消したら同じ場所をもう一度。消さなければ次の場所へ

include: stdlib.h、"ft_list.h"

```c
void	ft_list_remove_if(t_list **begin_list, void *data_ref, int (*cmp)(void *, void *))
{
	t_list *cur = *begin_list;

	if (cur == NULL)
		return ;
	if (cmp(cur->data, data_ref) == 0)
	{
		*begin_list = cur->next;
		free(cur);
		ft_list_remove_if(begin_list, data_ref, cmp);
	}
	else
		ft_list_remove_if(&cur->next, data_ref, cmp);
}
```

## 9. flood_fill

### flood_fill（Level 4）

「はみ出し」「違う文字」なら戻る → F にする → 上下左右

```c
typedef struct s_point
{
	int x;
	int y;
}	t_point;

void	fill(char **tab, t_point size, int x, int y, char c)
{
	if (x < 0 || y < 0 || x >= size.x || y >= size.y)
		return ;
	if (tab[y][x] != c)
		return ;
	tab[y][x] = 'F';
	fill(tab, size, x + 1, y, c);
	fill(tab, size, x - 1, y, c);
	fill(tab, size, x, y + 1, c);
	fill(tab, size, x, y - 1, c);
}

void	flood_fill(char **tab, t_point size, t_point begin)
{
	char c = tab[begin.y][begin.x];

	if (c == 'F')
		return ;
	fill(tab, size, begin.x, begin.y, c);
}
```
