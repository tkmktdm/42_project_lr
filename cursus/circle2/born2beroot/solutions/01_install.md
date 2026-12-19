# Born2beroot ① Debian のインストール

Debian 13 を、bonus のパーティション構成（暗号化 + LVM）でインストールする手順。
家で最初から再現できるように、入力する値と実際の画面を順番に載せている。

- 確認した環境: VirtualBox 7.0.26 / Debian 13.8.0 netinst (amd64) / Linux
- **パスワードはここに書かない。** 「決めたもの」とだけ書いてある
- `htakumi` の部分は自分の 42 のログイン名

## 完成形

subject 14ページの図と同じ構成にする。

```
sda
├─sda1                  500M   /boot       ← 暗号化しない
├─sda2                  1K                 ← 拡張パーティション（自動でできる）
└─sda5
  └─sda5_crypt                             ← ここから下が暗号化される
    ├─LVMGroup-root     10G    /
    ├─LVMGroup-swap     2.3G   [SWAP]
    ├─LVMGroup-home     5G     /home
    ├─LVMGroup-var      3G     /var
    ├─LVMGroup-srv      3G     /srv
    ├─LVMGroup-tmp      3G     /tmp
    └─LVMGroup-var--log 4G     /var/log
```

図のサイズは「適当な例」で、自分で適切に決めるよう subject に書かれている。同じサイズにする義務はない。

---

## 0. 準備

### 家でやるときの注意

- 学校の VM は `sgoinfre` にあり、この Git リポジトリには入っていない。家では**新しい VM を作って練習する**。
- VM のファイル（`.vdi`）を Git に入れるのは subject で禁止されている。
- 提出する署名（`signature.txt`）は、評価で使う VM のものと一致しないと 0 点。家の練習用 VM の署名と混ぜない。
- Apple Silicon の Mac では、この手順の amd64 版は使えない。UTM と arm64 版の Debian が必要で、`/boot/efi` が増えるなど画面も少し変わる。

### VM の設定

Debian 公式サイトから netinst の ISO（amd64）を入手し、VirtualBox の「新規」で作る。

| 項目 | 値 |
|---|---|
| 名前 | `born2beroot` |
| 種類 | Debian (64-bit) |
| 自動インストール | **`Skip Unattended Installation` にチェック**（自動で進むのを防ぐ） |
| メモリ | 2048 MB |
| CPU | 2 |
| ディスク | **32 GB**（VDI、可変サイズ） |
| EFI | 使わない（BIOS） |
| ネットワーク | NAT |

ディスクは最初から 32GB にする。20GB だと図と同じサイズは入らない。

---

## 1. 起動メニュー

![起動メニュー](images/01_boot_menu.png)

`Graphical install` を選んで `Enter`。

> **放っておくと音声読み上げ版が勝手に始まる。** すぐに画面をクリックして矢印キーを押すと、カウントダウンが止まる。
> 黒い画面に言語の一覧が出たら音声版なので、`Machine` → `Reset` でやり直す。

インストーラーの見た目がグラフィカルなだけで、Debian にデスクトップ環境が入るわけではない。

## 2. 言語からユーザー作成まで

![言語選択](images/02_language.png)

| 画面 | 入力 |
|---|---|
| Language | `English` |
| Location | `other` → `Asia` → `Japan` |
| Locale | `United States - en_US.UTF-8` |
| Keyboard | `American English`（US 配列の場合） |
| Hostname | **`htakumi42`**（ログイン名 + 42） |
| Domain name | 空欄 |
| Root password | 決めたもの（2回） |
| Full name | `htakumi`（表示名なので自由） |
| Username | **`htakumi`**（42 のログイン名） |
| User password | 決めたもの（2回） |

**パスワードの条件**: 10文字以上、大文字・小文字・数字を含む、同じ文字は3回まで連続可、ユーザー名を含まない。
ポリシーの設定はインストール後に行い、そのあと全員分を変え直す。

---

## 3. パーティション

`Partition disks` で **`Manual`** を選ぶ。

### 3-1. パーティションテーブル

1. `SCSI3 (0,0,0) (sda) - 34.4 GB ...` の行を選ぶ
2. `Create new empty partition table on this device?` → `Yes`

`sda` の下が `FREE SPACE` だけになれば OK。前回の残りがあっても、ここで消える。

### 3-2. sda1（/boot）

1. `FREE SPACE` → `Create a new partition`
2. サイズ `525M` → `Primary` → `Beginning`
3. `Mount point` を `/boot` にする
4. 下の画面になったら `Done setting up the partition`

![/boot の設定](images/03_boot_partition.png)

### 3-3. sda5（暗号化する部分）

1. `FREE SPACE` → `Create a new partition`
2. サイズは最初から入っている値（残り全部）のまま → **`Logical`**
3. `Mount point` → `Do not mount it`
4. 下の画面になったら `Done setting up the partition`

![sda5 の設定](images/04_sda5.png)

### 3-4. 暗号化

1. `Configure encrypted volumes` → `Yes`
2. `Create encrypted volumes` → **`/dev/sda5` だけ**にチェック
3. `Done setting up the partition` → `Finish` → `Yes`
4. 消去が始まったら **`Cancel`** で飛ばす（飛ばしても暗号化はかかる）

![消去中の画面](images/05_erasing.png)

5. 暗号化パスフレーズを2回入力（**起動のたびに使う。忘れると開けない**）

`Encrypted volume (sda5_crypt)` が増えれば成功。

![暗号化後の一覧](images/06_encrypted.png)

### 3-5. LVM

**ボリュームグループを作る**

1. `Configure the Logical Volume Manager` → `Yes`
2. `Create volume group` → 名前 `LVMGroup`
3. `/dev/mapper/sda5_crypt` だけにチェック

**論理ボリュームを7つ作る**

`Create logical volume` → `LVMGroup` → 名前 → サイズ、を7回繰り返す。

| 名前 | 入力するサイズ |
|---|---|
| `root` | `10GiB` |
| `swap` | `2.3GiB` |
| `home` | `5GiB` |
| `var` | `3GiB` |
| `srv` | `3GiB` |
| `tmp` | `3GiB` |
| `var-log` | `4GiB` |

> **単位は `G` ではなく `GiB` で入れる。** `G` は 1000 ごと、`GiB` は 1024 ごとに数える。
> `lsblk` は 1024 で数えるので、`5G` と入れると 4.7G と表示されてしまう。

![グループを選ぶ](images/07_lv_select_vg.png)
![名前を入れる](images/08_lv_name.png)
![サイズを入れる](images/09_lv_size.png)

サイズ欄に最初から入っている値は、全部消してから入力する。
最後に `Display configuration details` で確認し、合っていれば `Continue` → `Finish`。

![LVM の確認](images/10_lvm_details.png)

> 間違えたら `Delete logical volume` で消して作り直せる。**確認なしですぐ消える**ので、選んでいる行をよく見る。

### 3-6. 用途とマウントポイント

一覧で、各 LV の名前の**すぐ下にある `#1` の行**を開いて設定する。最初は `do not use` になっている。

![設定前](images/11_do_not_use.png)

1. `Use as` → `Ext4 journaling file system`
2. `Mount point` → フォルダを選ぶ
3. `Done setting up the partition`

![home の設定後](images/12_home_done.png)

| LV | Use as | Mount point |
|---|---|---|
| home | Ext4 | `/home` |
| root | Ext4 | `/` |
| srv | Ext4 | `/srv` |
| swap | **`swap area`** | なし |
| tmp | Ext4 | `/tmp` |
| var | Ext4 | `/var` |
| var-log | Ext4 | **`Enter manually`** → `/var/log` |

### 3-7. 確認して書き込む

LV の名前とマウントポイントが1つずつ対応しているか確認する。ずれやすいので注意。

![完成した一覧](images/13_overview.png)

`Finish partitioning and write changes to disk` → **`Yes`**（最初は `No` が選ばれている）。

![書き込みの確認](images/14_write.png)

`/boot` がこの一覧に出ないのは、暗号化の手順で先にフォーマットが済んでいるため。

---

## 4. パッケージとソフトの選択

| 画面 | 選ぶもの |
|---|---|
| Scan extra installation media? | `No` |
| Mirror country | `Japan` |
| Mirror | `deb.debian.org` |
| HTTP proxy | 空欄 |
| Participate in the package usage survey? | `No` |

![アンケート](images/15_popcon.png)

### Software selection（最重要）

最初はデスクトップ環境にチェックが入っている。**このまま進めてはいけない。**

![最初の状態](images/16_software_default.png)

**`SSH server` と `standard system utilities` の2つだけ**にする。

![正しい状態](images/17_software_ok.png)

> X.org や Wayland などのグラフィックサーバーを入れると、subject の決まりで **0 点**。
> `web server` は Apache が入る。bonus の WordPress は lighttpd を使うので付けない。

## 5. GRUB

![GRUB](images/18_grub.png)

1. `Install the GRUB boot loader to your primary drive?` → `Yes`
2. `Device for boot loader installation` → **`/dev/sda`**
3. `Installation complete` → `Continue` で再起動

![インストール完了](images/19_complete.png)

インストール用のディスクは自動で外れるので、そのまま `Continue` でよい。
またインストーラーのメニューが出たら、外れていないだけ。VirtualBox の `Devices` → `Optical Drives` からディスクを外して再起動する。

## 6. 最初の起動と確認

1. `Please unlock disk sda5_crypt` → 暗号化パスフレーズを入力（文字は見えないことがある）
2. `htakumi42 login:` → ユーザー名とパスワードでログイン
3. `lsblk` で構成を確認する

実際の結果:

![lsblk の結果](images/20_lsblk.png)

```
NAME                    MAJ:MIN RM  SIZE RO TYPE  MOUNTPOINTS
sda                       8:0    0   32G  0 disk
├─sda1                    8:1    0  500M  0 part  /boot
├─sda2                    8:2    0    1K  0 part
└─sda5                    8:5    0 31.5G  0 part
  └─sda5_crypt          254:0    0 31.5G  0 crypt
    ├─LVMGroup-root     254:1    0   10G  0 lvm   /
    ├─LVMGroup-swap     254:2    0  2.3G  0 lvm   [SWAP]
    ├─LVMGroup-home     254:3    0    5G  0 lvm   /home
    ├─LVMGroup-var      254:4    0    3G  0 lvm   /var
    ├─LVMGroup-srv      254:5    0    3G  0 lvm   /srv
    ├─LVMGroup-tmp      254:6    0    3G  0 lvm   /tmp
    └─LVMGroup-var--log 254:7    0    4G  0 lvm   /var/log
sr0                      11:0    1 1024M  1 rom
```

**見るところ**

- `TYPE` が `crypt` の行（`sda5_crypt`）の下に `lvm` が並んでいる → 暗号化した中に LVM がある
- 名前・サイズ・`MOUNTPOINTS` が subject の図と合っている
- `sda` と `sda5` は図（30.8G / 30.3G）より少し大きい。ディスクを 32GB にしたためで、問題ない
- `var--log` の `-` が2つなのは正しい表示。名前の中の `-` を、区切りの `-` と見分けるため

電源を切るときは、root で `poweroff`。`htakumi` でログインしているなら、先に `su -` で root になる。

---

## 困ったとき

| 症状 | 対処 |
|---|---|
| 黒い画面に言語の一覧が出た | 音声読み上げ版が始まっている。`Machine` → `Reset` |
| `Detecting network hardware` で1分以上止まる | `Machine` → `Reset`。今回はこれで先に進めた |
| マウスやキーボードが VM から戻らない | 右 `Ctrl` を1回押す |
| 作った覚えのないパーティションがある | 前回の残り。3-1 でテーブルを作り直す |
| ディスクが小さすぎた | VM の電源を切って下のコマンドで広げる（縮めることはできない） |
| 途中でやめたい | VM を閉じるときに `Save the machine state`。**VM を動かしたままログアウトしない** |

```bash
# 32GB に広げる（単位は MB）
VBoxManage modifymedium disk <.vdi の場所> --resize 32768
VBoxManage showmediuminfo disk <.vdi の場所>    # Capacity を確認
```

---

## 評価で聞かれそうなこと

**なぜ `/boot` だけ暗号化していない？**
カーネルは、暗号化を解除する前に読み込む必要があるから。

**LVM とは？**
ディスクをまとめて、そこから好きな大きさのボリュームを切り出す仕組み。後からサイズを変えやすい。

| 用語 | 意味 | 今回 |
|---|---|---|
| PV | 材料になるディスク | `sda5_crypt` |
| VG | PV をまとめたもの | `LVMGroup` |
| LV | VG から切り出した領域 | `root`、`home` など7つ |

**なぜ `/var/log` を分けた？**
ログが増え続けても、埋まるのは `var-log` だけで済み、`/` や `/var` の空きを減らさないから。

**マウントポイントとは？**
そのボリュームを、どのフォルダとして使うかという場所。

**swap とは？**
メモリが足りないときに使う、ディスク上の避難場所。

**なぜ Ext4？**
Debian の標準で安定していて、LV のサイズ変更に合わせて広げることも縮めることもできるから。

---

## 次にやること

- [ ] sudo を入れて、`htakumi` を `sudo` と `user42` に追加
- [ ] SSH をポート 4242 にし、root のログインを禁止
- [ ] UFW で 4242 だけを開ける
- [ ] パスワードポリシーを設定し、root を含む全員のパスワードを変更
- [ ] sudo のルール（3回まで、独自メッセージ、`/var/log/sudo/` に記録など）
- [ ] `monitoring.sh` と cron
- [ ] AppArmor が起動時に動いているか確認
- [ ] `README.md` と `signature.txt`
