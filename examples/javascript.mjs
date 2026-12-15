import { FiverrClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new FiverrClient({ apiKey });

  const search = await client.search({ q: "logo design" });
  console.log("search", search);
  const seller = await client.seller({ username: "inshape_studio" });
  console.log("seller", seller);
