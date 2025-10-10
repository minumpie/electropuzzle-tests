@pytest.mark.regress
@pytest.mark.smoke
@pytest.mark.dante
@qase.suite("Serp Lookuprate Positive")
class TestSerpLookupratePositive:
    """Набор позитивных тестов по lookuprate search"""

    @qase.id(304331)
    @qase.title("Проверка ручки hotel search engine results lookaprate")
    @qase.fields(
        ("severity", "normal"),
        ("priority", "high"),
        ("layer", "api"),
        ("automation", "automated"),
        ("description", ""),
        ("preconditions", ""),
    )
    @verify_asserts
    @pytest.mark.tc_id("PA-304331")
    def test_normal_hotel_search_engine_results_lookaprate(self, base_client, base_asserts, hp_req_simple,
                                                           prebook_req_simple):
        """Проверка ручки hotel search engine results lookaprate"""

        headers = HeadersNormal.aurum_tours_gmbh()
        checkin = DataTimeGenerator.generate_dates()["checkin_2"]
        checkout = DataTimeGenerator.generate_dates()["checkout_2"]
        language = "ru"
        currency = "EUR"

        with report_step("Запрос HP и получение данных о рейте"):
            hp_simple_res = hp_req_simple(base_client, headers, checkin, checkout,currency)

        with report_step("Запрос пребук"):
            price_increase_percent = 20

            prebook_res_simple = prebook_req_simple(base_client, headers, hp_simple_res["hotel_book_hash"],
                                                    price_increase_percent)

        with report_step("Запрос проверки Hotels Search Engine Results Page"):
            req_params = DapiBase.b2b_v3_search_lookuprate(prebook_res_simple["book_hash"], language)
            response = base_client.request(req_params["url"], headers, req_params["payload"])

            base_asserts.assert_response_code(response.status_code)
            base_asserts.assert_more(60.0, response.elapsed.total_seconds())
            base_asserts.assert_equal(response.json()["status"], "ok")