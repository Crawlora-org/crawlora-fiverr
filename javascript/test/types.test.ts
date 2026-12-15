import { FiverrClient } from "../src/index.js";

const client = new FiverrClient({ apiKey: "test-key" });
void client.gig({"username": "sample", "slug": "sample"});
void client.request("fiverr-gig", {"username": "sample", "slug": "sample"});
const streamResponse: Promise<Response> = client.request("fiverr-gig", {"username": "sample", "slug": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("fiverr-gig", {"username": "sample", "slug": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.gig({"username": "sample", "slug": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("fiverr-gig", {"username": "sample", "slug": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("fiverr-gig", {"username": "sample", "slug": "sample"}, { responseType: "text" });
void rawText;



// @ts-expect-error The selected operation requires its documented params.
void client.gig();
