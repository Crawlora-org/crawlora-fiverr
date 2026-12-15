require "json"
require "minitest/autorun"
require "crawlora/fiverr"

class PlatformClientTest < Minitest::Test
  def test_operation_allowlist_and_mocked_request
    calls = []
    transport = lambda do |url, headers, timeout|
      calls << [url, headers, timeout]
      { status: 200, headers: { "content-type" => "application/json" }, body: '{"ok":true}' }
    end
    client = Crawlora::Fiverr::Client.new(
      api_key: "test-key",
      base_url: "https://api.example.test/api/v1",
      transport: transport
    )

    result = client.request("fiverr-search", JSON.parse("{\"q\": \"logo design\"}"))
    assert_equal({ "ok" => true }, result)
    assert_equal 1, calls.length
    assert calls.first[0].start_with?("https://api.example.test/api/v1/fiverr/search"), calls.first[0]
    assert_equal ["test-key"], calls.first[1]["x-api-key"]
    assert_equal 3, Crawlora::Fiverr::Client.operation_count
    default_client = Crawlora::Fiverr::Client.new(api_key: "test-key", transport: transport)
    assert_equal "https://api.crawlora.net/api/v1", default_client.base_url
    assert_raises(Crawlora::Fiverr::Errors::ClientError) do
      client.request("unlisted-operation")
    end
  ensure
    client&.close
    default_client&.close
  end
end
