import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class FiverrClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-fiverr-js/0.1.0" });
    this["gig"] = (...args) => this.request("fiverr-gig", ...args);
    this["search"] = (...args) => this.request("fiverr-search", ...args);
    this["seller"] = (...args) => this.request("fiverr-seller", ...args);
  }
}

export { FiverrClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default FiverrClient;
