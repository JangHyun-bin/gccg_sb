"""batch_helpers — 인터리브 정렬 + 도메인 식별."""
import pytest

from batch_helpers import (
    DOMAINS,
    classify_domain,
    interleaved_order,
    make_batches,
    parse_catalog_key,
    slug_to_subject_dir,
)


def test_interleave_round_robin_3_subjects():
    """과목 1·2·3 round-robin: 1_X, 2_X, 3_X, 1_X, ..."""
    subj_topics = {
        1: ["s1/1_1_1", "s1/1_1_2", "s1/1_1_3"],
        2: ["s2/1_1_1", "s2/1_1_2"],
        3: ["s3/1_1_1", "s3/1_1_2", "s3/1_1_3"],
    }
    out = interleaved_order(subj_topics)
    assert out[:3] == ["s1/1_1_1", "s2/1_1_1", "s3/1_1_1"]
    assert out[3] == "s1/1_1_2"
    assert len(out) == 8


def test_interleave_handles_uneven_subjects():
    """과목 길이 다름 — 짧은 과목 끝나면 나머지로만."""
    subj_topics = {1: ["a", "b", "c", "d"], 2: ["x"], 3: ["y", "z"]}
    out = interleaved_order(subj_topics)
    assert out[:3] == ["a", "x", "y"]
    assert "d" in out
    assert len(out) == 7


def test_make_batches_default_10():
    topics = [f"t_{i}" for i in range(25)]
    batches = make_batches(topics, size=10)
    assert len(batches) == 3
    assert len(batches[0]) == 10
    assert len(batches[1]) == 10
    assert len(batches[2]) == 5


def test_make_batches_rejects_zero_size():
    with pytest.raises(ValueError, match="1 이상"):
        make_batches(["a", "b"], size=0)


def test_classify_domain_subject_1_system():
    """s1/1_1_* → system (과목 1 운영체제)."""
    assert classify_domain("s1/1_1_1_운영체제_개념") == "system"
    assert classify_domain("s1/1_1_4_쉘_스크립트") == "system"


def test_classify_domain_subject_1_network():
    """s1/1_2_* → network (과목 1 네트워크)."""
    assert classify_domain("s1/1_2_1_프로토콜") == "network"
    assert classify_domain("s1/1_2_5_IP_주소_체계") == "network"


def test_classify_domain_subject_3_database_all():
    """s3/* → database (과목 3 전체, 첫 숫자 무관)."""
    assert classify_domain("s3/1_1_1_데이터베이스_개념") == "database"
    assert classify_domain("s3/1_2_3_정규화_이해") == "database"
    assert classify_domain("s3/2_2_4_인덱스") == "database"
    assert classify_domain("s3/3_3_1_프로시저_이해") == "database"


def test_classify_domain_subject_2_development_all():
    """s2/* → development (과목 2 전체, 첫 숫자 무관)."""
    assert classify_domain("s2/1_1_1_데이터_타입") == "development"
    assert classify_domain("s2/2_4_1_보안_취약성_개념") == "development"
    assert classify_domain("s2/2_4_2_API") == "development"


def test_classify_domain_subject_1_development_rest():
    """s1/1_3_*, s1/2_*, s1/3_* → development."""
    assert classify_domain("s1/1_3_2_개발도구_설치") == "development"
    assert classify_domain("s1/2_1_1_설계_모델링_개념") == "development"
    assert classify_domain("s1/3_3_4_애플리케이션_배포_도구") == "development"


def test_classify_domain_rejects_bad_format():
    """'/' 없거나 prefix 's' 없으면 ValueError."""
    with pytest.raises(ValueError, match="형식"):
        classify_domain("1_1_1_운영체제_개념")  # / 없음
    with pytest.raises(ValueError, match="prefix"):
        classify_domain("1/1_1_1_운영체제_개념")  # s 없음


def test_parse_catalog_key():
    assert parse_catalog_key("s1/1_1_1_운영체제_개념") == (1, "1_1_1_운영체제_개념")
    assert parse_catalog_key("s3/3_4_1_쿼리_성능_측정_도구") == (3, "3_4_1_쿼리_성능_측정_도구")


def test_slug_to_subject_dir():
    assert slug_to_subject_dir(1) == "01_정보시스템기반기술"
    assert slug_to_subject_dir(2) == "02_프로그래밍언어활용"
    assert slug_to_subject_dir(3) == "03_데이터베이스활용"


def test_domains_constant_complete():
    assert "system" in DOMAINS
    assert "network" in DOMAINS
    assert "development" in DOMAINS
    assert "database" in DOMAINS
    assert len(DOMAINS) == 4
