use crawlora_fiverr::{Client, FiverrSearchParams, ModelFiverrSearchResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .fiverr
        .search(FiverrSearchParams {
            q: Some("logo design".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelFiverrSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
