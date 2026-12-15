require_relative "lib/crawlora/fiverr/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-fiverr"
  spec.version = Crawlora::Fiverr::VERSION
  spec.summary = "Fiverr API client for Crawlora (3 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Fiverr API. Access freelance gig search, gig details, and public seller profiles. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fiverr-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-fiverr", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-fiverr/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
