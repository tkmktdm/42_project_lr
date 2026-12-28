# ft_list_size（function）

## 問題文

```
Assignment name  : ft_list_size
Expected files   : ft_list_size.c
Allowed functions: None
--------------------------------------------------------------------------------

Write a function that returns the number of elements in a linked list.

The following header is provided (ft_list.h):

typedef struct s_list
{
    struct s_list   *next;
    void            *data;
}   t_list;

Your function must be declared as follows:

int	ft_list_size(t_list *begin_list);
```

### 日本語訳

連結リストの要素数を返す関数を書け。

構造体は ft_list.h で与えられる（next と data を持つ）。

## 解答

`int ft_list_size(t_list *begin_list);` — 渡される `ft_list.h`:

```c
typedef struct s_list
{
	struct s_list	*next;
	void			*data;
}	t_list;
```

```c
#include "ft_list.h"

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

## 解説

**考え方：** リストは「次の場所」を持った箱の列。NULL になるまで次へ進み、進んだ回数を数える。

`1 → 2 → 3 → NULL` のとき：

| 今の箱 | n | 次 |
|---|---|---|
| 1 | 1 | 2 へ |
| 2 | 2 | 3 へ |
| 3 | 3 | NULL へ |
| NULL | 3 | 終わり |

**なんで？**

- **`begin_list = begin_list->next` は？** 配列の `i++` と同じ役目。「次の箱へ移る」
- **元のリストは壊れない？** 壊れない。動かしているのは関数の中のコピーだけ
- **空のリストは？** 最初から NULL なので while に入らず、0 を返す
