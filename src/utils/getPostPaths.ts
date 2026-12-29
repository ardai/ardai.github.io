import { getRelativeLocaleUrl } from "astro:i18n";
import config from "@/config";

export function getPostUrl(id: string, locale = config.site.lang) {
  return getRelativeLocaleUrl(locale, `posts/${id}`);
}
