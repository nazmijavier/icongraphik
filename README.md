# IconGraphik

[Browse the library](https://icongraphik.com/library) · [Install](https://icongraphik.com/install) · [Figma plugin](https://www.figma.com/community/plugin/1685393903679180914) · [MCP setup](https://icongraphik.com/mcp)

Use **2,700 Outline icons** in React, React Native, Vue or Svelte. Add one editable component with shadcn, or install a framework package and import icons by name. The [free SVG sources](icongraphik/) also include **1,153 Duotone icons**.

## Add a single React component

Run this in a project configured for shadcn.

```sh
npx shadcn@latest add https://icongraphik.com/r/home.json
```

```tsx
import { HomeIcon } from "@/components/icons/home"

export function HomeLink() {
  return <a href="/"><HomeIcon width={20} height={20} /> Home</a>
}
```

Find another slug in the [registry index](registry.json) and replace `home` in the URL. The CLI writes the component into your project so you can edit its SVG directly.

## Install a framework package

Choose the command for your app. Each package exposes one default export per icon.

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

Use `@icongraphik/native/home`, `@icongraphik/vue/home` or `@icongraphik/svelte/home` for the other frameworks.

## Design and AI tools

- [Open the Figma plugin](https://www.figma.com/community/plugin/1685393903679180914) to work with icons in your design file.
- [Connect your AI editor](https://icongraphik.com/mcp) to `https://icongraphik.com/api/mcp` to search the library by name and style.
- [Explore illustration sets](https://icongraphik.com/library/illustrations) for onboarding, product states and games.

## Build from source

[Outline](icongraphik/outline.json) and [Duotone](icongraphik/duotone.json) map `category/name` keys to SVG markup for a `0 0 24 24` viewBox. Both files use the [MIT license](icongraphik/LICENSE).

```sh
python3 scripts/build_icongraphik.py
```

The script uses the Python standard library to generate the Outline registry in `dist/icongraphik/r/` and all four packages in `dist/icongraphik/packages/`. Local package filenames use a local build hash.

## Existing Meya Icons projects

The original `meya-icons` package and [SVG paths](icons/) are available for existing projects. See the [legacy documentation](MEYA.md) for usage and credits.
