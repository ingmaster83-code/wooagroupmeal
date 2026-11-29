# -*- coding: utf-8 -*-
"""우아집단급식 사이트 설정 (공통 템플릿 _tpl_localdata 사용)"""
import re
SLUG = 'wooagroupmeal'
BRAND = '우아집단급식'
SRC_KEY = 'group_meal_facilities'
SOURCES = []
NOUN = '집단급식소'
NOUN_LIST = '집단급식소(학교·어린이집·병원·산업체)'
DETAIL = True
LD_TYPE = 'LocalBusiness'
TYPES = ['어린이집', '학교', '산업체', '병원', '사회복지시설', '공공기관']
H1 = '전국 집단급식소 찾기'
HERO = '학교·어린이집·병원·산업체 집단급식소 4만 5천 곳을 지역별로 확인하세요'
SEARCH_PH = '지역 검색 (예: 수원시 영통동, 구미시 공단동)'
TITLE_HOME = '전국 집단급식소 찾기 %s곳 - 학교·어린이집·병원·산업체 | 우아집단급식'
DESC_HOME = '전국 집단급식소 %s곳의 이름·주소·전화번호·시설 규모를 시군구·동별로 정리했습니다. 어린이집·학교·병원·산업체 급식소를 찾아보세요.'
NOTE = '이 정보는 행정안전부 인허가 데이터(공공데이터포털 LOCALDATA)에서 영업/정상으로 등록된 집단급식소입니다. 폐업·이전 반영에 시차가 있고 급식 단가·식단은 제공되지 않으니 필요하면 해당 기관에 직접 확인하세요.'
SOURCE_FAQ = '행정안전부가 공공데이터포털(LOCALDATA)에 공개한 집단급식소 인허가 데이터에서 영업/정상 상태인 곳을 정리했습니다.'
NO_PRICE_FAQ = '제공되지 않습니다. 인허가 데이터에는 이름·주소·전화번호·시설 규모 등만 있어 식단과 급식 단가는 기관에 직접 확인하세요. 학교 급식 식단은 우아급식에서 볼 수 있습니다.'
GUIDE_TITLE = '집단급식소 이용 안내'
GUIDE_DESC = '집단급식소가 무엇인지, 어떤 정보가 공개되는지 정리했습니다.'
GUIDE_HTML = '<h2 class="group-title">1. 집단급식소란</h2><p class="lead">집단급식소는 학교·어린이집·병원·사회복지시설·산업체·공공기관 등에서 특정 다수인에게 계속적으로 음식물을 공급하는 급식시설입니다(식품위생법·학교급식법 등 관련 규정에 따라 신고).</p><h2 class="group-title">2. 찾는 방법</h2><ol class="lead"><li><a href="/region/">지역별</a>에서 시도·시군구·동을 고릅니다.</li><li><a href="/type/">종류</a>(어린이집·학교·산업체·병원 등)로 좁힙니다.</li></ol><p class="lead">학교 급식 식단표는 <a href="https://wooameal.wooahouse.com">우아급식</a>에서 확인하세요.</p>'
ABOUT = '우아집단급식은 행정안전부가 공공데이터포털(LOCALDATA)에 공개한 <b>집단급식소 인허가 데이터</b> 중 영업/정상 상태인 곳을 정리합니다. 종류는 위생업태 기준이며 시설 규모(소재지 면적)가 있으면 상세에 표시합니다. 식단·단가는 제공되지 않으며 매월 새로 받아 갱신합니다.'


def classify(r, name):
    v = (r.get("위생업태명") or r.get("업태구분명") or "").strip()
    return v if v in ("어린이집", "학교", "산업체", "병원", "사회복지시설", "공공기관") else "기타"


def extras(r):
    out = {}
    try:
        a = float((r.get("소재지면적") or "").strip())
    except ValueError:
        a = 0
    if a > 0:
        out["소재지 면적"] = "%g㎡" % round(a, 1)
    return out
