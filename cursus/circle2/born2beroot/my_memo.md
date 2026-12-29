# B2B の作業時の自分のメモ

「補足」「訂正」は Claude が足したところ。評価の前に、自分の言葉で言えるか確かめる。

## 目次

- [用語](#用語): Rocky Linux と Debian / UFW / AppArmor / sudo
- [コマンド](#コマンド): aa-status / groupadd / usermod / visudo / 確認用
- [つまずいたこと](#つまずいたこと)

---

## 用語

### Rocky Linux と Debian の違い

**補足**

| | Debian | Rocky Linux |
|---|---|---|
| 系統 | 独立（Ubuntu の元） | Red Hat Enterprise Linux (RHEL) 互換 |
| パッケージ | `.deb` / `apt` | `.rpm` / `dnf` |
| セキュリティ | AppArmor | SELinux |
| ファイアウォール（この課題） | UFW | firewalld |

Debian を選んだ理由: 課題で、システム管理が初めての人に強く勧められているから。

### UFW

**訂正**: 元のメモは「UTW」。

**補足**: Uncomplicated Firewall。どのポートへの通信を通すかを、簡単なコマンドで決めるファイアウォール。この課題では 4242 だけを開ける。

### AppArmor って何？

**補足**: プログラムごとに、触ってよいファイルや機能を制限する仕組み。普通の権限（`rwx`）は「誰が」実行したかで制限するが、AppArmor は「どのプログラムが」で制限する。

### sudo って何？

**補足**: 許可されたユーザーが、root などの権限でコマンドを実行するためのコマンド。入れるのは root ではなく**自分の**パスワード。誰が何を実行したかを記録できる。

---

## コマンド

### aa-status

AppArmor が動いているかと、何を制限しているかを表示する。

**補足**: root の権限が必要。`apparmor module is loaded.` と出れば有効。

### groupadd

**補足**: グループを作る。成功すると何も表示されない。

```
# groupadd user42
```

参考: https://www.tohoho-web.com/linux/cmd/groupadd.html

### usermod

`-a`: `-G` で指定したグループを、ユーザーの追加グループに加えるオプション。

複数のグループを加える場合は、**スペースを入れずにカンマ `,` でつないで** 1 かたまりにする。

```
# usermod -aG group2,group3 yamada
```

**補足**

- `-a` を忘れて `-G` だけにすると、指定しなかった追加グループから外れてしまう。
- 変更は、ログインし直すと反映される。

参考: https://www.tohoho-web.com/linux/cmd/usermod.html

### visudo

sudoers ファイルを安全に編集するコマンド。
sudoers は、どのユーザーが何を実行できるかを記述した設定ファイル。

**補足**

- 安全な理由: 仮のファイル（`.tmp`）に書かせて、書き間違いがないか調べてから本物と置き換える。
- 今回のルールは `/etc/sudoers.d/born2beroot` に書いた。
  ```
  $ sudo visudo -f /etc/sudoers.d/born2beroot
  ```
- 保存時に `What now?` と出たら書き間違い。`e` で編集に戻る。

参考: https://qiita.com/buntafujikawa/items/0083b8aa1bd0e97748aa

### 確認用

**補足**

| コマンド | 分かること |
|---|---|
| `id htakumi` | 入っているグループの一覧 |
| `getent group user42` | `user42` に入っているユーザー |
| `sudo whoami` | sudo が使えるか（`root` と出れば OK） |
| `sudo -k` | sudo にパスワードを忘れさせる（もう一度聞かれるようになる） |

---

## つまずいたこと

### sudo が最初から入っていなかった

sudo は最初からインストールされていると思っていたけど、Debian では `command not found` になった。

Ubuntu はデフォルトで入るが、Debian ではインストール時に root のパスワードを決めたかどうかで変わる。

| root のパスワード | sudo |
|---|---|
| 設定した（今回） | 入らない。root になって手動で入れる |
| 空欄にした | 自動で入る |

```
$ su -
# apt update
# apt install sudo
```

**訂正**: 元のメモは「管理者の Su ユーザー」。管理者のユーザー名は **root** で、`su` はユーザーを切り替えるコマンド。

### usermod で Usage が表示された

**補足**: `usermod -aG sudo user42 htakumi` とスペースで区切ったのが原因。`sudo,user42` で通った。
