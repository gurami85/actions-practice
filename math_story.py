from math_utils import calculate_compound_interest

def math_story(name, a, b, c):
    final_amount = calculate_compound_interest(a, b, c)['final_amount']
    result = f'{name}은 투자원금 {a}를 {b}%의 연수익률 상품에 {c}년 동안 투자한 결과, 총 자산을{final_amount}로 불렸다.'
    return result
