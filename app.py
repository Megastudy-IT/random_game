import streamlit as st
import random

st.set_page_config(page_title="기업 랜덤뽑기 게임", page_icon="🎯", layout="centered")

companies = [
    "CJ제일제당", "농심", "오뚜기", "삼양식품", "빙그레", "매일유업", "남양유업", "SPC삼립", "파리바게뜨", "배스킨라빈스 코리아",
    "던킨", "교촌치킨", "bhc", "BBQ", "굽네치킨", "맘스터치", "버거킹 코리아", "롯데리아", "투썸플레이스", "스타벅스 코리아",
    "메가MGC커피", "컴포즈커피", "이디야커피", "할리스", "풀무원", "동원F&B", "하이트진로", "오비맥주", "롯데칠성음료", "코카콜라음료",
    "아모레퍼시픽", "설화수", "헤라", "라네즈", "이니스프리", "에뛰드", "LG생활건강", "더후", "CNP", "닥터그루트",
    "클리오", "페리페라", "구달", "토리든", "에이피알", "메디큐브", "달바", "롬앤", "정샘물", "올리브영",
    "나이키 코리아", "아디다스 코리아", "휠라", "뉴발란스 코리아", "데상트코리아", "언더아머 코리아", "프로스펙스", "르꼬끄 스포르티브 코리아", "무신사", "젝시믹스",
    "안다르", "MLB", "스파오", "탑텐", "코오롱스포츠", "K2", "블랙야크", "노스페이스 코리아",
    "삼성전자", "LG전자", "애플 코리아", "네이버", "카카오", "쿠팡", "배달의민족", "당근", "토스", "야놀자",
    "여기어때", "넥슨", "넷마블", "엔씨소프트", "크래프톤", "펄어비스", "SK텔레콤", "KT", "LG유플러스",
    "CJ ENM", "하이브", "SM엔터테인먼트", "JYP엔터테인먼트", "YG엔터테인먼트", "SPOTV", "TVING", "쿠팡플레이", "SOOP", "아프리카TV",
    "넷플릭스 코리아", "디즈니플러스 코리아", "티빙",

    "현대자동차", "기아", "현대모비스", "현대백화점", "신세계", "이마트", "SSG닷컴", "롯데쇼핑", "롯데월드", "GS리테일",
    "홈플러스", "다이소", "코웨이", "쿠쿠", "청호나이스", "한국콜마", "코스맥스", "애경산업", "미샤", "AHC",
    "비욘드", "네이처리퍼블릭", "더샘", "홀리카홀리카", "에스쁘아", "브링그린", "닥터자르트", "라운드랩", "스킨푸드", "바이오더마 코리아",
    "자라 코리아", "H&M 코리아", "유니클로 코리아", "ABC마트 코리아", "LF", "삼성물산 패션부문", "한섬", "F&F", "이랜드", "코오롱FnC",
    "아워홈", "신세계푸드", "현대그린푸드", "본아이에프", "놀부", "더본코리아", "매드포갈릭", "아웃백 코리아", "쉐이크쉑 코리아", "서브웨이 코리아",
    "도미노피자 코리아", "피자헛 코리아", "파파존스 코리아", "요기요", "마켓컬리", "11번가", "G마켓", "옥션", "인터파크", "위메프",
    "티몬", "오늘의집", "직방", "다방", "번개장터", "중고나라", "리디", "밀리의서재", "왓챠", "멜론",
    "지니뮤직", "FLO", "SOOP Global", "네이버웹툰", "카카오엔터테인먼트", "카카오페이지", "웹젠", "컴투스", "데브시스터즈", "NHN",
    "NHN Cloud", "한글과컴퓨터", "안랩", "알서포트", "뱅크샐러드", "비바리퍼블리카", "업비트", "빗썸", "삼성증권", "미래에셋증권",
    "키움증권", "신한카드", "KB국민카드", "현대카드", "우리카드", "하나카드", "메리츠화재", "DB손해보험"
]

st.title("기업 랜덤뽑기 게임")
st.write("마케팅 프로젝트 주제 기업을 랜덤으로 뽑아보세요.")

if "picked" not in st.session_state:
    st.session_state.picked = []

available_companies = [c for c in companies if c not in st.session_state.picked]

st.info(f"전체 기업 수: {len(companies)}개")
st.info(f"남은 기업 수: {len(available_companies)}개")

col1, col2 = st.columns(2)

with col1:
    if st.button("랜덤 뽑기", use_container_width=True):
        if available_companies:
            selected = random.choice(available_companies)
            st.session_state.picked.append(selected)
            st.success(f"선정 기업: {selected}")
        else:
            st.warning("모든 기업을 다 뽑았습니다.")

with col2:
    if st.button("초기화", use_container_width=True):
        st.session_state.picked = []
        st.rerun()

st.divider()

st.subheader("뽑힌 기업 목록")

if st.session_state.picked:
    for i, company in enumerate(st.session_state.picked, start=1):
        st.write(f"{i}. {company}")
else:
    st.write("아직 뽑힌 기업이 없습니다.")

st.divider()

st.subheader("전체 기업 목록")
st.dataframe(
    {"기업명": companies},
    use_container_width=True
)