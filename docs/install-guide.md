# 법카 정리 스킬 설치 안내 (매니저님용)

영림원 법인카드 화면에서 "법카 정리해줘"라고 하면 Claude가 비용계정과 적요를 채워줍니다.
처음 한 번만 아래 1~3을 하면 됩니다.

## 1. 크롬 확장 설치 (5분)
1. 크롬에서 크롬 웹 스토어에 들어가 **Claude** 확장을 검색해 [Chrome에 추가]를 누릅니다.
   (claude.com/chrome 에서 바로 들어갈 수도 있습니다.)
2. 오른쪽 위 퍼즐 아이콘 → Claude 옆 핀을 눌러 고정합니다.
3. Claude 아이콘을 눌러 **회사 계정**으로 로그인합니다.

## 2. 스킬 켜기 확인 (1분)
1. claude.ai → 왼쪽 아래 이름 → **Customize → Skills** 로 들어갑니다.
2. 목록에 **card-expense-entry** 가 있고 켜져 있는지 확인합니다.
   - 목록에 없으면: 관리자에게 받은 `card-expense-entry.zip` 을 [+] → Create skill → Upload a skill 로 올립니다.
   - 업로드 메뉴가 안 보이면: Settings → Capabilities 에서 "코드 실행 및 파일 생성(Create and edit files)"을 켭니다.

## 3. 사용하기 (매달)
1. 크롬에서 영림원에 로그인 → `법인카드사용내역회계전표생성(개인)` 화면을 엽니다.
2. Claude 아이콘을 눌러 옆 패널을 엽니다.
3. **"법카 정리해줘"** 라고 입력합니다.
4. Claude가 묻는 것에 번호로 답합니다. (처음이면 6개월 학습 → 카드 확인 → 기간 선택)
5. 마지막에 나오는 표를 보고 영림원 화면에서 검토합니다. 고칠 행이 있으면 `12: 팀운영비(교통) / 회식 택시비` 처럼 알려줍니다.
6. **전표처리와 상신은 직접** 누릅니다. Claude는 누르지 않습니다.

처음 영림원 사이트에 들어가면 Claude가 사이트 접근 허용을 물어볼 수 있습니다. 영림원 주소면 허용해 주세요.

---

# 관리자(Claude 조직 소유자)용

## 전체 배포 (추천)
1. claude.ai → **Organization settings → Plugins & skills**
2. **Policy** 탭에서 "Cloud code execution and file creation"과 "Skills"가 켜져 있는지 확인
3. 오른쪽 위 **Add → Upload a skill** → `card-expense-entry.zip` 업로드
4. 조직 전원에게 바로 배포되고 기본으로 켜집니다.

스킬을 고칠 때는 새 zip을 같은 방법으로 다시 올리면 전원에게 반영됩니다.

## Claude in Chrome 허용
- Enterprise 플랜은 Claude in Chrome이 기본으로 꺼져 있습니다. 관리자 설정에서 켜 주세요.
- 접속 허용 사이트 목록(allowlist)을 쓰고 있다면 영림원 주소를 추가해 주세요.

## 특정 매니저에게만 주고 싶을 때
- 스킬을 가진 사람이 Customize → Skills → 스킬 옆 [...] → **Share** 로 사람을 지정합니다. (받는 사람은 사용만 가능, 수정 불가)
- Share 버튼이 안 보이면 소유자가 Plugins & skills → Policy 에서 공유를 허용해야 합니다.
- 개인 플랜(Pro/Max)에는 공유 기능이 없어서 각자 zip을 올려야 합니다.
