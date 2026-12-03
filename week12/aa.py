import pandas as pd


def 정제(df):
    cleaned_df = df.copy()

    # 1단계: 점수가 비어 있는 행을 삭제한다.
    cleaned_df = cleaned_df.dropna(subset=['점수'])
    print(f"점수 결측 행 삭제 후: {len(cleaned_df)}행")

    # 2단계: 모든 열의 값이 같은 중복 행을 삭제한다.
    cleaned_df = cleaned_df.drop_duplicates()
    print(f"중복 행 삭제 후: {len(cleaned_df)}행")

    # 3단계: 반과 과목 값의 앞뒤 공백을 제거한다.
    cleaned_df['반'] = cleaned_df['반'].str.strip()
    cleaned_df['과목'] = cleaned_df['과목'].str.strip()
    print(f"공백 제거 후: {len(cleaned_df)}행")

    # 4단계: 점수가 0점 이상 100점 이하인 행만 남긴다.
    cleaned_df = cleaned_df[cleaned_df['점수'].between(0, 100)]
    print(f"점수 범위 적용 후: {len(cleaned_df)}행")

    return cleaned_df


def 반별평균(df):
    statistics = df.groupby('반')['점수'].agg(['count', 'mean', 'median', 'max']).round(2)
    print(statistics)
    return statistics['mean']


if __name__ == "__main__":
    df = pd.read_csv('scores_2026.csv')
    cleaned_df = 정제(df)
    print(cleaned_df.head(5)) 
    print(cleaned_df['점수'].mean())

    # 과목이 수학인 행만 필터링한다.
    math_df = cleaned_df[cleaned_df['과목'] == '수학']
    print(f"수학 행 수: {len(math_df)}")

    # 1반이면서 점수가 90점 이상인 행만 필터링한다.
    high_score_df = cleaned_df[(cleaned_df['반'] == '1반') & (cleaned_df['점수'] >= 90)]
    print(f"1반 90점 이상 행 수: {len(high_score_df)}")

    # 반별 점수 평균을 계산한다.
    average_by_class = cleaned_df.groupby('반')['점수'].mean()
    print(average_by_class)

    # 과목과 반별 점수 평균을 계산한다.
    average_by_subject_and_class = cleaned_df.groupby(['과목', '반'])['점수'].mean()
    print(average_by_subject_and_class)

    # 반별 통계표를 출력하고 평균 Series를 반환받는다.
    class_averages = 반별평균(cleaned_df)
    print(class_averages)