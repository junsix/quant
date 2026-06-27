# 04. Grinold 펀더멘털 법칙: IC를 운용 성과(IR)로 번역하고 breadth로 분산하기

> 한 줄 요약: 예측의 질(IC)과 베팅의 수(breadth)가 곱으로 결합해 운용 성과(IR)를 만든다는 것이 Grinold의 펀더멘털 법칙이다. 핵심은 $\mathrm{IR}=\mathrm{IC}\cdot\sqrt{\mathrm{BR}}$ 이며, 이 제곱근은 독립 베팅을 늘릴수록 신호 대 잡음이 $\sqrt{N}$ 으로 좋아진다는 통계의 결과다. 그러나 베팅이 자기상관·횡단면 상관으로 묶이면 유효 breadth가 줄고, 제약과 비용이 transfer coefficient를 1보다 작게 깎으며, 최종 복리 성장은 IR의 제곱에 비례한다. 정직하게 검증하면 이론 IR과 실현 IR의 격차가 곧 우리가 잃는 정보의 양이다.

- **선행 지식**: trading03(Sharpe/연율화, IR과의 구분), stats06(부트스트랩, $1/\sqrt{N}$ 의 의미), stats03(상관과 유효 표본), trading06(Kelly와 로그성장), A03(IC 측정)
- **짝 노트북**: `../../lab/notebooks/alpha/04_펀더멘털법칙IR과breadth.ipynb`
- **상태**: 🟢 정리 완료

## 1. 왜 필요한가

알파를 찾는 사람은 두 종류의 질문 사이에서 길을 잃는다. 하나는 "내 신호가 다음 달 수익률을 얼마나 잘 맞히나"이고, 다른 하나는 "그 신호로 운용하면 위험 대비 얼마를 버나"이다. 앞은 예측의 정확도(information coefficient, IC), 뒤는 운용의 성과(information ratio, IR)다. 둘은 다른 단위의 양이고, 초보가 가장 자주 헷갈리는 지점이 바로 이 둘의 관계다.

IC가 0.05라는 말은 신호와 실현 수익률의 횡단면 상관이 0.05라는 뜻이다. 직관적으로는 "거의 맞히지 못한다"로 들린다. 0.05는 1에서 한참 멀기 때문이다. 그런데 같은 IC로 운용한 두 매니저가 전혀 다른 IR을 낼 수 있다. 한 명은 한 해에 종목 50개를 매달 갈아치우고, 다른 한 명은 1년에 한 번 10개만 고른다. 약한 예측이라도 독립적으로 여러 번 반복하면 운이 평균으로 씻겨 나가고 실력이 드러난다. 이 "여러 번"을 정량화한 것이 breadth이고, 약한 IC가 운용 성과로 증폭되는 통로가 바로 breadth다.

Grinold(1989)의 펀더멘털 법칙은 이 직관을 한 줄로 압축한다.

$$
\mathrm{IR} = \mathrm{IC}\cdot\sqrt{\mathrm{BR}}
$$

이 장의 목표는 세 가지다. 첫째, 이 공식이 **어디서 나오는지** 유도해서 제곱근이 왜 등장하는지(stats06의 $1/\sqrt{N}$ 과 같은 뿌리)를 인과로 이해한다. 둘째, 공식이 깔고 있는 가정(베팅의 독립성)이 깨질 때 breadth가 어떻게 깎이는지(자기상관 보정, transfer coefficient)를 본다. 셋째, 이론이 약속하는 IR과 실제 백테스트가 주는 IR 사이의 격차를 정직하게 측정해, 그 격차가 곧 제약·비용·상관이 먹어 치운 정보임을 확인한다. 이 법칙은 알파를 만드는 공식이 아니라 알파가 어디서 새는지를 알려주는 회계 장부다.

## 2. IR과 IC: 두 개의 비율을 정확히 구분하기

### 2.1 information ratio의 정의

IR은 액티브 수익을 액티브 위험으로 나눈 비율이다. 벤치마크 대비 초과수익 $\alpha_t = r_{p,t} - r_{b,t}$ 를 액티브 수익, 그 표준편차(추적오차, tracking error)를 액티브 위험이라 하면

$$
\mathrm{IR} = \frac{\mathbb{E}[\alpha]}{\operatorname{std}(\alpha)} = \frac{\mathbb{E}[\alpha]}{\mathrm{TE}}
$$

Sharpe 비율(trading03)이 무위험수익률 대비 총수익을 총위험으로 나눈 것이라면, IR은 벤치마크 대비 초과수익을 추적오차로 나눈 것이다. 둘 다 "단위 위험당 보상"이라는 형태는 같지만 분자·분모의 기준점이 다르다. 롱숏 시장중립 포트폴리오에서는 벤치마크가 0(현금)이라 IR과 Sharpe가 사실상 같아진다. 이 장의 롱숏 백테스트가 그 경우다.

연율화는 trading03과 동일하다. 액티브 수익이 (근사적으로) iid이면 $\mathrm{IR}_{\text{연}} = \mathrm{IR}_{\text{일}}\cdot\sqrt{252}$ 다. 분자 $\mathbb{E}[\alpha]$ 는 $\times 252$, 분모 $\mathrm{TE}$ 는 $\times\sqrt{252}$ 라 비율에는 $\sqrt{252}$ 만 남는다.

### 2.2 information coefficient의 정의

IC는 신호 $s_{i}$ 와 다음 기간 실현 수익률 $r_{i}$ 의 횡단면 상관이다. 매 시점 $t$ 마다 그 시점의 종목 단면에서

$$
\mathrm{IC}_t = \operatorname{corr}_i\!\big(s_{i,t},\; r_{i,t+1}\big)
$$

를 구하고, 시간에 걸쳐 평균한 $\overline{\mathrm{IC}} = \mathbb{E}_t[\mathrm{IC}_t]$ 를 그 신호의 IC라 부른다(측정은 A03에서 다뤘다). 순위 기반(Spearman)으로 재면 이상치에 강하다. IC는 $[-1, 1]$ 의 무차원 수이고, 주식 단면 신호에서 시간평균 IC가 0.05만 돼도 "쓸 만하다"고 본다. 0.1을 넘으면 의심부터 해야 한다. 거의 항상 데이터스누핑이거나 미래 정보 누설이다.

핵심 구분: IC는 신호 하나의 예측력이고 시점마다 측정한다. IR은 그 신호로 운용한 포트폴리오의 성과이고 시계열 전체에서 측정한다. 펀더멘털 법칙은 이 둘을 잇는 다리다.

## 3. 펀더멘털 법칙의 유도

### 3.1 한 번의 베팅: 신호에서 액티브 수익으로

가장 단순한 모형부터 세운다. 시점 $t$ 에 표준화된 신호 $s_{i,t}$ (단면 평균 0, 표준편차 1)가 있고, 실현 초과수익 $r_{i,t+1}$ 도 단면에서 표준화돼 있다고 하자. IC의 정의에 따라 신호와 수익을 선형으로 묶으면

$$
r_{i,t+1} = \mathrm{IC}\cdot s_{i,t} + u_{i,t+1}, \qquad \operatorname{corr}(s, u)=0
$$

가 된다($\mathrm{IC}$ 가 회귀계수이자 상관계수인 것은 양변이 표준화돼 있기 때문이다). 신호에 비례해 베팅한다면, 곧 포지션 $w_{i,t}\propto s_{i,t}$ 로 잡으면, 한 시점의 기대 액티브 수익은 신호와 수익의 내적이고 그 기댓값은 $\mathrm{IC}$ 에 비례한다. 신호 하나로 만든 베팅의 신호 대 잡음은 $\mathrm{IC}$ 정도다. IC가 작다는 것은 한 번의 베팅에서는 거의 운에 묻힌다는 뜻이다.

### 3.2 BR개의 독립 베팅을 더하기

펀더멘털 법칙의 심장은 여기다. 서로 (근사적으로) **독립인 베팅이 $\mathrm{BR}$ 개** 있다고 하자. breadth $\mathrm{BR}$ 은 독립적인 예측 기회의 수다. 각 베팅 $k$ 의 액티브 수익을 $a_k$ 라 하면, 단순화를 위해 각 베팅이 같은 기대값 $\mathbb{E}[a_k] = c\cdot\mathrm{IC}$ 와 같은 분산 $\operatorname{Var}(a_k)=\sigma_a^2$ 를 가진다고 두자($c$ 는 베팅 크기 상수). 포트폴리오의 총 액티브 수익은 합이다.

$$
\alpha = \sum_{k=1}^{\mathrm{BR}} a_k
$$

기댓값은 선형이라 그냥 더해진다.

$$
\mathbb{E}[\alpha] = \sum_{k=1}^{\mathrm{BR}} \mathbb{E}[a_k] = \mathrm{BR}\cdot c\cdot\mathrm{IC}
$$

분산은 다르다. **독립 가정**(이 가정을 반드시 기억하라) 아래에서는 공분산 항이 모두 0이라 분산도 그냥 더해진다.

$$
\operatorname{Var}(\alpha) = \sum_{k=1}^{\mathrm{BR}} \operatorname{Var}(a_k) + 2\sum_{k<l}\underbrace{\operatorname{Cov}(a_k, a_l)}_{=\,0\ (\text{독립})} = \mathrm{BR}\cdot\sigma_a^2
$$

이 비대칭(기댓값은 $\mathrm{BR}$ 에 비례, 분산도 $\mathrm{BR}$ 에 비례하지만 표준편차는 $\sqrt{\mathrm{BR}}$ 에 비례)이 모든 것을 만든다. IR을 계산하면

$$
\mathrm{IR} = \frac{\mathbb{E}[\alpha]}{\operatorname{std}(\alpha)} = \frac{\mathrm{BR}\cdot c\cdot\mathrm{IC}}{\sqrt{\mathrm{BR}}\cdot\sigma_a} = \frac{c}{\sigma_a}\cdot\mathrm{IC}\cdot\sqrt{\mathrm{BR}}
$$

비례상수 $c/\sigma_a$ 를 1로 흡수하는 표준화(각 베팅의 액티브 수익 단위를 IC가 곧 신호 대 잡음이 되도록 잡음) 아래에서

$$
\boxed{\;\mathrm{IR} = \mathrm{IC}\cdot\sqrt{\mathrm{BR}}\;}
$$

이것이 펀더멘털 법칙이다. 분자가 분모보다 $\sqrt{\mathrm{BR}}$ 배 빠르게 자라기 때문에, 약한 IC라도 독립 베팅을 많이 쌓으면 IR이 자란다.

### 3.3 $\sqrt{\mathrm{BR}}$ 은 곧 $\sqrt{N}$: stats06과 같은 뿌리

이 제곱근은 새로운 마법이 아니다. stats06에서 본 표본평균의 표준오차 $\operatorname{std}(\bar X) = \sigma/\sqrt{N}$ 와 정확히 같은 현상이다. $\mathrm{BR}$ 개의 독립 베팅을 평균낸다고 보면, 베팅 하나의 신호 대 잡음 $\mathrm{IC}$ 에 $\sqrt{\mathrm{BR}}$ 이 곱해져 전체 신호 대 잡음이 $\mathrm{IC}\cdot\sqrt{\mathrm{BR}}$ 이 된다. 독립 관측을 $N$ 개 모으면 신호 대 잡음(SNR)이 $\sqrt{N}$ 으로 개선된다는 대수의 법칙이, 베팅의 언어로 다시 나타난 것이다.

이 동일성을 기억하면 두 가지 함정을 피한다. 첫째, **독립이 아닌 베팅은 $N$ 개로 세면 안 된다.** 평균의 표준오차도 관측이 상관되면 $\sigma/\sqrt{N}$ 보다 크다(유효 표본 크기가 줄어든다, stats03). breadth도 똑같이 깎인다(아래 4절). 둘째, breadth를 두 배로 늘려도 IR은 $\sqrt{2}\approx 1.41$ 배밖에 안 는다. IR을 두 배로 만들려면 breadth를 네 배로 늘려야 한다. 수확체감이 제곱근에 박혀 있다.

### 3.4 역산: IR=1을 원하면 얼마나 넓어야 하나

법칙을 거꾸로 쓰면 운용 목표를 설계 사양으로 바꿀 수 있다. 좋은 매니저의 기준선인 연 IR=1을 IC=0.05인 신호로 달성하려면

$$
\mathrm{BR} = \left(\frac{\mathrm{IR}}{\mathrm{IC}}\right)^2 = \left(\frac{1}{0.05}\right)^2 = 400
$$

즉 한 해에 **독립 베팅 400개**가 필요하다. breadth는 보통 종목 수와 리밸런싱 빈도의 곱으로 본다.

$$
\mathrm{BR} \approx (\text{종목 수}) \times (\text{연 리밸런싱 횟수})
$$

종목 50개를 매월(연 12회) 갈아치우면 $50\times 12 = 600$ 으로 넉넉해 보인다. 그러나 이 600은 **베팅이 모두 독립일 때의 상한**이다. 같은 종목의 이번 달 베팅과 다음 달 베팅은 신호가 천천히 바뀌니 강하게 상관돼 있고, 같은 시점의 종목들은 같은 시장·섹터를 공유하니 또 상관돼 있다. 진짜로 셀 수 있는 독립 베팅은 600보다 한참 적다. 이 깎임이 다음 절의 주제다.

## 4. 베팅의 독립성이 깨질 때: 유효 breadth

### 4.1 자기상관 보정

가장 흔한 위반은 시간 방향의 자기상관이다. 신호가 천천히 변하면(예: 밸류 팩터, 저변동성 팩터) 이번 기간 포지션과 다음 기간 포지션이 거의 같다. 두 베팅은 새로운 정보가 아니라 같은 정보를 두 번 센 것에 가깝다. 베팅의 1차 자기상관을 $\rho$ 라 하면, 상관된 베팅 열의 유효 개수는 stats03의 유효 표본 크기 논리를 따라

$$
\mathrm{BR}_{\text{eff}} \approx \mathrm{BR}\cdot\frac{1-\rho}{1+\rho}
$$

로 줄어든다. AR(1) 과정에서 분산 합의 공분산 항을 더해 보면 이 보정인자 $(1-\rho)/(1+\rho)$ 가 나온다. $\rho=0$ 이면 보정인자 1(깎임 없음), $\rho\to 1$ 이면 0으로 무너진다. $\rho=0.5$ 면 $(1-0.5)/(1+0.5)=1/3$ 이라 유효 breadth가 셋 중 하나로 준다.

해석: **신호가 끈적일수록(자기상관이 높을수록) 같은 종목·같은 빈도라도 실제 베팅 수는 적다.** 느린 신호는 리밸런싱을 자주 해 봐야 같은 베팅을 반복할 뿐이라 IR이 기대만큼 오르지 않는다. 빠른 신호(낮은 $\rho$)는 회전이 비싸도 breadth를 진짜로 늘린다. 이 긴장이 신호 설계의 핵심이다.

### 4.2 횡단면 상관

시간뿐 아니라 단면에서도 베팅은 묶인다. 같은 시점 종목들이 공통 요인(시장, 섹터)에 노출되면 그 베팅들은 독립이 아니다. 극단적으로 모든 종목이 완전 상관이면 50종목 베팅은 사실 베팅 1개다. 시장중립화(베타 헤지), 섹터중립화로 공통 노출을 빼낼수록 단면 베팅의 독립성이 회복돼 유효 breadth가 종목 수에 가까워진다. 이 장의 롱숏 포트폴리오를 단면 평균 0(달러 중립)으로 만드는 이유의 절반이 여기 있다. 나머지 절반은 시장 방향 베팅을 제거해 IR의 분모(추적오차)를 신호의 단면 분산만으로 채우기 위함이다.

## 5. transfer coefficient: 이상과 현실의 거리

### 5.1 제약과 비용이 정보를 깎는다

3절의 유도는 포지션을 신호에 정확히 비례($w\propto s$)하게 잡을 수 있다고 가정했다. 현실은 그렇지 못하다. 공매도 금지, 종목별 비중 상한, 회전율 한도, 거래비용, 유동성 제약이 이상적 포지션을 실현 가능한 포지션으로 찌그러뜨린다. Clarke, de Silva, Thorley(2002)는 이 손실을 한 숫자로 묶었다. transfer coefficient는 이상적 포지션과 실제 포지션의 (위험조정) 상관이다.

$$
\mathrm{TC} = \operatorname{corr}\big(w^{\text{ideal}},\; w^{\text{real}}\big), \qquad 0 \le \mathrm{TC} \le 1
$$

이상적 포지션을 100% 구현하면 $\mathrm{TC}=1$, 제약 때문에 신호의 절반만 전달되면 $\mathrm{TC}=0.5$ 식이다. 펀더멘털 법칙의 일반화된 형태는

$$
\boxed{\;\mathrm{IR}_{\text{실현}} = \mathrm{TC}\cdot\mathrm{IC}\cdot\sqrt{\mathrm{BR}_{\text{eff}}}\;}
$$

TC는 항상 1 이하라 실현 IR은 이론 IR보다 작거나 같다. 같은 IC, 같은 breadth라도 제약이 빡빡하면 성과가 떨어진다. 거꾸로, 백테스트의 실현 IR과 이론 IR을 비교하면 TC를 역산할 수 있다. 격차가 크면 우리가 제약·비용으로 잃고 있는 정보가 많다는 신호다(이 정량화와 처방이 A06의 주제다). TC는 알파를 추가로 찾는 일이 아니라 이미 가진 알파를 덜 흘리는 일이라, 실무에서 IC를 높이는 것보다 쉬울 때가 많다.

### 5.2 정직성의 회계

이 절은 이 트랙의 정직성 원칙이 가장 날카롭게 드러나는 곳이다. 우리는 IR을 세 조각으로 분해했다.

$$
\mathrm{IR}_{\text{실현}} = \underbrace{\mathrm{TC}}_{\le 1,\ \text{구현 손실}} \times \underbrace{\mathrm{IC}}_{\text{예측의 질}} \times \underbrace{\sqrt{\mathrm{BR}_{\text{eff}}}}_{\le\sqrt{\mathrm{BR}},\ \text{상관 손실}}
$$

세 조각 모두 위쪽으로는 한계가 있고 아래쪽으로만 새기 쉽다. IC는 데이터스누핑을 빼면 줄고, $\mathrm{BR}_{\text{eff}}$ 는 자기상관·횡단면 상관으로 줄고, TC는 비용·제약으로 줄고, 게다가 알파는 남이 발견하면 소멸한다(crowding). 백테스트가 약속하는 화려한 IR은 거의 항상 이 네 누수를 무시한 상한이다. 정직한 결론은 "이 신호가 돈을 번다"가 아니라 "이 누수를 다 반영하고도 무엇이 남는가"다.

## 6. IR과 복리 성장: Kelly로 이어지는 다리

IR은 위험조정 성과의 척도일 뿐 그 자체가 돈은 아니다. 실제로 얼마를 복리로 불리는지는 trading06의 Kelly로 이어진다. 단일 자산 연속시간 근사에서 로그 부의 최적 레버리지는 $f^\* = \mu/\sigma^2$ 였다. 알파 운용에 옮기면 최적 레버리지는 액티브 수익의 IR에 비례하고($f^\*\propto \mathrm{IR}/\mathrm{TE}$), 그 레버리지에서 장기 로그성장률의 최댓값은

$$
g^\* \;\propto\; \frac{\mathrm{IR}^2}{2}
$$

이 된다. IR이 분자에 들어가 $f^\*=\mu/\sigma^2$ 를 만들고, 그것을 다시 성장률 $g = f\mu - \tfrac12 f^2\sigma^2$ 에 대입하면 최적점에서 $g^\* = \mu^2/(2\sigma^2) = \mathrm{IR}^2/2$ 가 나온다(연율 단위). 두 가지 함의가 있다. 첫째, **복리 성장은 IR의 제곱에 비례한다.** IR을 두 배로 만들면 성장은 네 배가 된다. IR 사냥의 보상이 제곱으로 커진다는 뜻이다. 둘째, 이것은 상한이다. Kelly 레버리지는 변동성과 추정오차에 극도로 민감해, 실무에서는 fractional Kelly(절반 이하)로 내려 쓴다. IR 추정 자체에 표준오차가 크다는 점(trading03)을 생각하면, 풀 Kelly가 약속하는 $\mathrm{IR}^2/2$ 는 실현되기 어려운 천장이다.

## 7. 손으로 푸는 예제

작은 수치로 펀더멘털 법칙의 전 과정을 손으로 따라간다. 신호의 시간평균 IC가 $\mathrm{IC}=0.05$, 유니버스 종목 수 $N=50$, 리밸런싱은 월 1회라 연 12회라 하자.

**1) 명목 breadth.** 종목 수와 빈도의 곱이다.

$$
\mathrm{BR} = N\times(\text{연 빈도}) = 50\times 12 = 600
$$

**2) 자기상관 보정.** 베팅의 1차 자기상관이 $\rho=0.5$ 라 하면 (신호가 꽤 끈적한 경우)

$$
\mathrm{BR}_{\text{eff}} = \mathrm{BR}\cdot\frac{1-\rho}{1+\rho} = 600\cdot\frac{1-0.5}{1+0.5} = 600\cdot\frac{0.5}{1.5} = 200
$$

명목 600개 중 실제로 독립인 베팅은 200개. 셋 중 하나만 새 정보다.

**3) 이론 IR.** 펀더멘털 법칙에 넣는다.

$$
\mathrm{IR}_{\text{이론}} = \mathrm{IC}\cdot\sqrt{\mathrm{BR}_{\text{eff}}} = 0.05\cdot\sqrt{200} = 0.05\times 14.142 = 0.707 \approx 0.71
$$

(보정 없이 $\sqrt{600}$ 으로 셌다면 $0.05\times 24.49 = 1.22$ 로 부풀려진다. 자기상관을 무시하면 IR을 1.7배 과대평가한다.)

**4) transfer coefficient 적용.** 공매도 제약과 비용으로 신호의 60%만 전달된다($\mathrm{TC}=0.6$)고 하면

$$
\mathrm{IR}_{\text{실현}} = \mathrm{TC}\cdot\mathrm{IR}_{\text{이론}} = 0.6\times 0.707 = 0.424 \approx 0.42
$$

이론이 약속한 0.71 중 실제로 손에 쥐는 것은 0.42다. 0.29는 구현 과정에서 샜다.

**5) 복리 성장 한계.** Kelly 상한은 실현 IR의 제곱이다.

$$
g^\* \propto \frac{\mathrm{IR}_{\text{실현}}^2}{2} = \frac{0.424^2}{2} = \frac{0.180}{2} = 0.090
$$

즉 연 로그성장의 천장이 약 9%다. 이론 IR로 계산했다면 $0.707^2/2 = 0.25$, 곧 25%로 보였을 것이다. TC와 자기상관을 정직하게 반영하면 천장이 25%에서 9%로 내려앉는다.

짝 노트북에서 같은 다섯 숫자(600, 200, 0.71, 0.42, 0.090)를 파이썬으로 재계산해 본문과 일치하는지 `assert`로 확인한다. 손으로 푼 공식과 코드가 같은 값을 내는지 직접 대조하면, 라이브러리 출력을 검산하는 감각이 생긴다.

## 8. 실전 적용

짝 노트북에서 합성/실데이터 패널 위에 다음을 수행한다.

1. A03에서 만든 단면 신호(예: 단기 반전, 과거 수익률)의 시간평균 IC와 IC 자기상관을 실측한다. 종목 수와 리밸런싱 빈도로 명목 breadth를 만들고, 자기상관으로 유효 breadth를 보정한다.
2. 보정된 유효 breadth로 이론 IR $=\mathrm{IC}\cdot\sqrt{\mathrm{BR}_{\text{eff}}}$ 를 계산한다.
3. 같은 신호로 단면 가중 롱숏(달러 중립) 포트폴리오를 백테스트해 실현 IR(액티브 수익 / 추적오차)을 구한다.
4. 이론 IR과 실현 IR의 격차로 transfer coefficient $\mathrm{TC} = \mathrm{IR}_{\text{실현}}/\mathrm{IR}_{\text{이론}}$ 를 역산한다.
5. breadth 실험: 상위·하위 5/20/50종목으로 포트폴리오를 만들어 IR이 $\sqrt{\mathrm{breadth}}$ 곡선을 따라 오르는지 그린다.
6. 실현 IR로 $g^\* = \mathrm{IR}^2/2$ 의 복리 성장 천장을 추정하고 Kelly의 한계(trading06)와 연결한다.

핵심은 "IR이 높다"가 아니라 "이론 IR과 실현 IR의 격차가 어디서 오는가"를 분해하는 일이다. 합성 데이터에는 강한 알파가 없으므로(panel.py는 의도적으로 약한 지속성만 심는다) 실측 IC가 0 근처로 나올 수 있고, 그러면 이론·실현 IR 모두 노이즈에 묻힌다. 그것이 정직한 오프라인 결론이다. 신호가 노이즈일 때 펀더멘털 법칙은 "noise를 아무리 넓게 펴도 noise"라고 정직하게 말해 준다.

## 9. 흔한 실수 / 함정

- ❌ IC와 IR을 같은 척도로 본다. IC는 예측의 단면 상관(시점별), IR은 운용 성과(시계열)다. 둘을 잇는 것이 $\sqrt{\mathrm{BR}}$ 이다.
- ❌ breadth를 종목 수×빈도로만 세고 끝낸다. 신호가 끈적이면(자기상관 높으면) 유효 breadth가 $\frac{1-\rho}{1+\rho}$ 배로 깎인다. 명목 600이 유효 200이 되는 일이 흔하다.
- ❌ 리밸런싱을 무작정 늘려 breadth를 키운다. 느린 신호는 자주 거래해 봐야 같은 베팅 반복이라 $\mathrm{BR}_{\text{eff}}$ 가 안 늘고, 회전비용만 늘어 TC가 떨어진다.
- ❌ 이론 IR을 실현 IR로 착각해 자본을 배분한다. TC<1이라 실현은 항상 작다. 백테스트가 약속하는 IR은 누수를 무시한 상한이다.
- ❌ 횡단면 상관(시장·섹터)을 헤지하지 않은 롱숏. 공통 노출이 베팅을 묶어 유효 breadth가 종목 수보다 한참 작아진다.
- ❌ IR로 풀 Kelly 레버리지를 쓴다. $g^\*=\mathrm{IR}^2/2$ 는 천장일 뿐, IR 추정오차와 변동성 민감도 때문에 실무는 fractional Kelly다.
- ✅ IR을 $\mathrm{TC}\cdot\mathrm{IC}\cdot\sqrt{\mathrm{BR}_{\text{eff}}}$ 로 분해해 어느 항에서 새는지 매번 확인한다. 격차가 곧 잃은 정보다.
- ✅ 실현 IR을 백테스트로 측정하고 이론 IR과 대조해 TC를 역산한다. 그 숫자가 1에서 얼마나 먼지가 구현 품질의 척도다.

## 10. 핵심 정리 (한 문단)

펀더멘털 법칙 $\mathrm{IR}=\mathrm{IC}\cdot\sqrt{\mathrm{BR}}$ 은 예측의 질(IC)과 독립 베팅의 수(breadth)가 곱으로 결합해 운용 성과(IR)를 만든다고 말한다. 제곱근은 독립 베팅 $\mathrm{BR}$ 개를 모으면 기댓값은 $\mathrm{BR}$ 에, 표준편차는 $\sqrt{\mathrm{BR}}$ 에 비례해 신호 대 잡음이 $\sqrt{\mathrm{BR}}$ 로 개선된다는 stats06의 $1/\sqrt{N}$ 과 같은 통계다(독립 가정이 핵심). 그러나 베팅이 시간 자기상관 $\rho$ 로 묶이면 유효 breadth가 $\mathrm{BR}\cdot\frac{1-\rho}{1+\rho}$ 로 깎이고, 횡단면 공통 노출도 breadth를 줄인다. 제약·비용은 transfer coefficient $\mathrm{TC}=\operatorname{corr}(w^{\text{ideal}}, w^{\text{real}})\le 1$ 로 실현 IR을 $\mathrm{IR}_{\text{실현}}=\mathrm{TC}\cdot\mathrm{IC}\cdot\sqrt{\mathrm{BR}_{\text{eff}}}$ 까지 깎는다. 최종 복리 성장은 $g^\*\propto\mathrm{IR}^2/2$ 로 IR 제곱에 비례하지만, 추정오차 때문에 풀 Kelly는 천장일 뿐이다. 정직한 검증은 이론 IR과 실현 IR의 격차를 측정해 그것이 자기상관·상관·비용·crowding이 먹은 정보임을 인정하는 데서 시작한다.

## 참고 자료

- Grinold, R. (1989), "The Fundamental Law of Active Management" (원논문, $\mathrm{IR}=\mathrm{IC}\sqrt{\mathrm{BR}}$)
- Grinold, R. & Kahn, R., *Active Portfolio Management* (펀더멘털 법칙의 표준 교과서, breadth와 IC 측정)
- Clarke, R., de Silva, H. & Thorley, S. (2002), "Portfolio Constraints and the Fundamental Law of Active Management" (transfer coefficient 도입)
- Kelly, J. (1956) 및 trading06 (로그성장과 최적 레버리지)
- trading03(Sharpe/IR 구분), stats06(부트스트랩과 $1/\sqrt{N}$), stats03(상관과 유효 표본 크기)
