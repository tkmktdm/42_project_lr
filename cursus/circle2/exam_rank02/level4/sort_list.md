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

ノードはつなぎ替えず、data だけ交換する。交換したら先頭からやり直す（遅いが確実）。

## 解説

**考え方：** sort_int_tab と同じ。隣どうしを見て、逆なら**中身だけ**入れ替えて最初に戻る。

| sort_int_tab | sort_list |
|---|---|
| `tab[i]` | `cur->data` |
| `tab[i + 1]` | `cur->next->data` |
| `i = 0` | `cur = lst` |
| `i++` | `cur = cur->next` |
| `tab[i] > tab[i + 1]` | `cmp(...) == 0` |

`3 → 1 → 2` のとき：

| 今の並び | 見る2つ | すること |
|---|---|---|
| 3 1 2 | 3 と 1 | 逆 → 中身を入れ替えて最初へ |
| 1 3 2 | 1 と 3 | 合っている → 次へ |
| 1 3 2 | 3 と 2 | 逆 → 中身を入れ替えて最初へ |
| 1 2 3 | 最後まで | 全部合っている → 終わり |

**なんで？**

- **`cmp` が 0 なら逆？** そう。0 以外が「正しい順番」。strcmp と意味が違うので注意
- **箱のつなぎを変えないのは？** 中身だけ替えれば、リストの先頭が変わらない。だから最後に `lst` を返すだけで済む
- **`cur && cur->next` は？** 空のリストと、最後の1個で止まるため。次がないと比べられない
