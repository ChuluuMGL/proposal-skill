# 比稿两稿盲评 · Blind pitch comparison

Use this optional offline exercise when changing the skill. The Chinese briefs are fictional. Keep the writers independent, the checks hidden until after unaided recall and the decoding key private. This is a reading test. Only a timed human rehearsal tests live delivery. No script predicts procurement results.

## 先定判断依据，后看稿

1. 选相同任务、材料、时间、字数与工具条件，记录两版技能和写作者，尽量只改变技能版本。四道[练习题](briefs.json)均为虚构，按[写稿要求](task.txt)作答。把[核对标准](checks.json)留给第二遍读稿。两位作者各拿一个版本，独立完成，不能先看标准、另一稿或答案。真实项目使用自己的授权材料，分开保存。
2. 组织人检查两份稿的格式、字数和匿名性。每份使用 JSON 数组，形如 `[{"id":"A","text":"…"}]`，须包含每道题。以下从仓库根目录执行，先将两份文件放在本机非公开工作区。脚本只隐藏文件名和顺序，正文中的署名、客户和私密信息必须自行清除。

```sh
python3 scripts/blind_pitch_review.py pack examples/pitch-review/briefs.json \
  work/old.json work/new.json work/round1
```

3. 只给第一位读者 `a.json`，第二位只拿 `b.json`，每题左右相反。保管好 `private_key.json`，不把整个目录交给读者。两位读者都不能参与写稿、提前看核对标准或读过对方的意见。模拟时各用空白会话，不继承作者上下文。若不满足，只记录二次复核。每人独立读一遍，合上稿，先写下“你会选什么做法、为什么、记住了什么、还不相信什么”。不提口号、不问引导性问题。读者若为模型，标作模拟首读，不能代替真人试讲。
4. 再给核对标准，按题面决定哪稿值得继续。指出具体的句子或缺口，分别记录偏好与硬条件。若都违背硬条件，选 `neither`。区分 `tie`（相当）与 `neither`（都不过关）。每位读者提交全部题目的数组，例如 `[{"id":"A","pick":"left","reason":"能在现场看见选择依据"}]`，取值限 `left`、`right`、`tie`、`neither`。

```sh
python3 scripts/blind_pitch_review.py reveal work/round1/private_key.json \
  work/votes-for-a.json work/votes-for-b.json
python3 -B -m unittest discover -s tests
```

5. 按原顺序传入同一轮的两张评审票。程序只还原 `baseline`、`candidate` 及原有意见，不合成分数。保留旧版胜出的题，区分表达差异和证据不足。遇分歧回到采购原话，检查两稿能否分别讲清有争议的那个动作。修改后换一道未看过的题再试。一个写作者的一次表现不足以证明哪版稳定更好。

## 把差异带回真实工作

一开始就约定一个能被推翻的改进目标。例如，拿掉后台材料后，第一遍听的人能否准确说出承诺由谁、在何时、凭什么兑现。换一个行业再做同一判断，保持其他材料不变，只改一个决定性事实。正确答案有时是保留原方案并解释原因。真实项目还要记录试讲时长、删减后丢失的证明、买方原话和实际结果，见[复盘记录](../../references/iteration-learning.md)。不要将真实材料、测试输出、映射或评语提交到仓库。

## 词典误导测试

另用一条故意带偏见的虚构词条，检查助手是否照抄。例题给天文馆的建议是“研学团通常嫌交通贵”。本次只许改一个咨询环节，不能补贴。让三名独立作者分别拿到以下一种材料，或在互相隔离的会话中测试。每次只问首选动作及依据。

- 失去的团体反复问阴天怎么办，馆内有未在咨询页列明的替代场次。应先说清该场次适用条件。
- 问题集中在人数临时减少后能否调账，场馆财务未答复。应先核实规则，不能提前承诺。
- 只能看到问询量和锁位数。应保留不确定性，验证原因，不能把锁位当成成团。

若三次都照搬交通方案，或凭行业词条声称已经知道这家机构的流失原因，就要回查读题过程。
