<p align="center">
  <a href="https://icongraphik.com">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/readme/hero-dark.png">
      <img alt="IconGraphik: 6,164 free icons and illustrations" src="assets/readme/hero-light.png" width="100%">
    </picture>
  </a>
</p>

<p align="center">
  <a href="https://icongraphik.com/library"><b>Browse the library</b></a>
  &nbsp;·&nbsp;
  <a href="https://icongraphik.com/install">Install</a>
  &nbsp;·&nbsp;
  <a href="https://www.figma.com/community/plugin/1685393903679180914">Figma plugin</a>
  &nbsp;·&nbsp;
  <a href="https://icongraphik.com/mcp">MCP for AI editors</a>
</p>

<p align="center">
  <a href="https://icongraphik.com/library"><img alt="Free assets: 6,164" src="https://img.shields.io/badge/free_assets-6%2C164-2FA35A?style=flat-square"></a>
  <a href="icongraphik/outline.json"><img alt="Outline: 2,700 free" src="https://img.shields.io/badge/outline-2%2C700_free-141414?style=flat-square"></a>
  <a href="icongraphik/duotone.json"><img alt="Duotone: 1,153 free" src="https://img.shields.io/badge/duotone-1%2C153_free-141414?style=flat-square"></a>
  <a href="registry.json"><img alt="shadcn registry" src="https://img.shields.io/badge/shadcn-registry-141414?style=flat-square"></a>
  <a href="icongraphik/LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-737373?style=flat-square"></a>
</p>

IconGraphik is an icon and illustration library for product interfaces. Every icon sits on the same 24 px grid, so a dashboard, a checkout and an empty state all look like one product. **6,164 assets are free.** Copy them into Figma, install them in your framework, or add a single icon with shadcn.

## What's free

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/bento-dark.png">
  <img alt="Free assets: 2,700 Outline, 1,153 Duotone and 1,040 Color Duo icons, 973 Isometric illustrations in 48 sets, 255 flags and 43 cursors" src="assets/readme/bento-light.png" width="100%">
</picture>

| Asset | Free | Where to get it |
| --- | ---: | --- |
| Outline icons | **2,700** | This repository (MIT), the shadcn registry, React, React Native, Vue and Svelte packages, the Figma plugin |
| Duotone icons | **1,153** | This repository (MIT) and the [Library](https://icongraphik.com/library) |
| Color Duo icons | **1,040** | The [Library](https://icongraphik.com/library): recolour, then copy or export |
| Isometric illustrations | **973** in 48 sets | The [Library](https://icongraphik.com/library/illustrations), one ZIP per set with SVG and EPS |
| Flags | **255** | The [Library](https://icongraphik.com/library), in full colour |
| Cursors | **43** | The [Library](https://icongraphik.com/library), in full colour |
| **Total** | **6,164** | |

Outline is free for every interface icon except the AI category. Copy an SVG or download a PNG from the Library without signing in.

## Quick start

### Add one icon with shadcn

Run this in a project configured for shadcn. The CLI writes an editable component into your project.

```sh
npx shadcn@latest add https://icongraphik.com/r/home.json
```

```tsx
import { HomeIcon } from "@/components/icons/home"

export function HomeLink() {
  return (
    <a href="/">
      <HomeIcon width={20} height={20} /> Home
    </a>
  )
}
```

Every free Outline icon has a registry item. Find a slug in [`registry.json`](registry.json) and replace `home` in the URL.

### Install a framework package

Each package has one default export per icon, so you only ship the icons you import.

```sh
# React
npm install https://icongraphik.com/packages/react-db718fbaaca8.tgz

# React Native
npm install react-native-svg https://icongraphik.com/packages/native-db718fbaaca8.tgz

# Vue
npm install https://icongraphik.com/packages/vue-db718fbaaca8.tgz

# Svelte
npm install https://icongraphik.com/packages/svelte-db718fbaaca8.tgz
```

```js
import HomeIcon from "@icongraphik/react/home"
```

Use `@icongraphik/native/home`, `@icongraphik/vue/home` or `@icongraphik/svelte/home` in the other frameworks. Icons use `currentColor`, so they follow the text colour around them.

### Design and AI tools

- **Figma.** [Open the plugin](https://www.figma.com/community/plugin/1685393903679180914) and paste icons as editable vectors.
- **AI editors.** [Connect your editor](https://icongraphik.com/mcp) or any MCP client to `https://icongraphik.com/api/mcp` to search icons by name and style.
- **Stickers.** Copy any icon or illustration as a 512 px sticker for WhatsApp, Telegram or Instagram.

## Styles

| Style | Free | Look |
| --- | --- | --- |
| Outline | 2,700 icons | 1.3 px lines on the 24 grid, outlined into shapes |
| Duotone | 1,153 icons | The Outline lines plus a 30% tint |
| Color Duo | 1,040 icons | Two colours with a 1.65 px ink line and a soft fill |
| Stroke, Stroke Duotone, Sharp, Filled | Pro | Live strokes, square corners or solid shapes |
| Glass | Pro | 295 colour icons with a frosted glass front |
| Animated | Pro | Icons that draw themselves in |

Pro also unlocks every illustration set: 5,853 illustrations in 292 sets, from Paper Cut and Sticker to Isometric, Blueprint and Pixel Art. [See pricing](https://icongraphik.com/pricing).

## Build from source

[`icongraphik/outline.json`](icongraphik/outline.json) and [`icongraphik/duotone.json`](icongraphik/duotone.json) map `category/name` keys to SVG markup for a `0 0 24 24` viewBox.

```sh
python3 scripts/build_icongraphik.py
```

The script uses only the Python standard library. It writes the Outline registry to `dist/icongraphik/r/` and the four framework packages to `dist/icongraphik/packages/`. Local package filenames use a local build hash.

## License

The icon sources in [`icongraphik/`](icongraphik/) are [MIT](icongraphik/LICENSE): use them in personal, commercial and client work. Other free assets downloaded from [icongraphik.com](https://icongraphik.com) follow the terms shown on the site. Pro styles and Pro illustrations are not part of this repository and are licensed only to Pro members.

## Existing Meya Icons projects

The original `meya-icons` package and its [SVG paths](icons/) stay available for existing projects. See the [legacy documentation](MEYA.md) for usage and credits.
