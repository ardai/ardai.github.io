import { defineAstroPaperConfig } from "./src/types/config";

export default defineAstroPaperConfig({
  site: {
    url: "https://ardai.github.io/",
    title: "Arda İnceoğlu",
    description: "Research and engineering notes on machine learning, robotics and applied AI.",
    author: "Arda İnceoğlu",
    profile: "https://web.itu.edu.tr/inceoglua/",
    timezone: "Europe/Istanbul",
  },
  socials: [
    { name: "github", url: "https://github.com/ardai" },
    { name: "linkedin", url: "https://www.linkedin.com/in/arda-inceoglu/" },
  ],
  shareLinks: [
    { name: "linkedin", url: "https://www.linkedin.com/sharing/share-offsite/?url=" },
  ],
});
