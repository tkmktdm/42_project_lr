# sort_list（function）

## 問題文

```
Assignment name  : sort_list
Expected files   : sort_list.c
Allowed functions: None
--------------------------------------------------------------------------------

Write a function that sorts a linked list using the function cmp, and returns
a pointer to the first element of the sorted list.

cmp(a, b) returns a non-zero value if a and b are in the right order, and 0
otherwise. Duplicate values are kept.

The following structure is used (define it in your file to be safe):

typedef struct s_list t_list;

struct s_list
{
    int     data;
    t_list  *next;
};

Your function must be declared as follows:

t_list	*sort_list(t_list *lst, int (*cmp)(int, int));
```

### 日本語訳

関数 cmp を使って連結リストを並べ替え、並べ替えたリストの最初の要素へのポインタを返す関数を書け。

cmp(a, b) は a と b が正しい順番なら 0 以外を、そうでなければ 0 を返す。同じ値は残す。

構造体を使う（data が int であることに注意）。渡されるヘッダが壊れていることがあるので、ファイルの中で自分で定義しておくと安全。

## 解答

`t_list *sort_list(t_list *lst, int (*cmp)(int, int));`
`cmp(a, b)` は a と b が正しい順番なら 0 以外を返す。並べ替えたリストの先頭を返す。

`list.h`（渡される。**data が int** なので Level 3 の ft_list.h とは違う）:

```c
typedef struct s_list	t_list;

struct s_list
{
	int		data;
	t_list	*next;
};
```

```c
typedef struct s_list	t_list;

struct s_list
{
	int		data;
	t_list	*next;
};

t_list	*sort_list(t_list *lst, int (*cmp)(int, int))
{
	t_list	*cur;
	int		tmp;

	cur = lst;
	while (cur && cur->next)
	{
		if (!cmp(cur->data, cur->next->data))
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

ノードはつなぎ替えず、data だけ交換する。交換したら先頭からやり直す（遅いが確実）。
