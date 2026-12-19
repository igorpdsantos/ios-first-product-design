# Implementação: Next.js e React Native/Expo

**Conferido em 19/12/2026.** Ler a versão no `package.json` e a documentação dela antes de usar qualquer API daqui. Não atualizar dependência como efeito colateral de tarefa de design.

## Sumário
1. Next.js · 2. Tailwind · 3. Base de CSS · 4. Expo/React Native · 5. Componente tocável · 6. Verificação

## 1. Next.js (16.x)
- Server Component por padrão; `'use client'` no menor nó interativo.
- `next/font` (self-host, fonte variável); com Tailwind 4: `variable` + `@theme inline { --font-sans: var(--font-x) }`.
- `next/image`: `sizes` sempre que fluido; imagem de LCP com `preload` (o `priority` foi depreciado no 16) e/ou `fetchPriority="high"`; `qualities` padrão `[75]`.
- `loading.tsx` com skeleton da geometria real. Não cobre dado dinâmico lido no `layout` do mesmo segmento: mover ou envolver em `<Suspense>`.
- `error.tsx` é Client Component; `retry()` (16.3+) refaz o fetch; `global-error` precisa de `<html>`/`<body>` e não herda o CSS global.
- `not-found.tsx` e estado vazio são telas desenhadas.
- View transitions: `<ViewTransition>` do React em `page.tsx`, não no layout; voltar do navegador não anima; tratar `prefers-reduced-motion` à mão. https://nextjs.org/docs/app/guides/view-transitions
- Next 16: `middleware.ts` virou `proxy.ts`; `params`, `searchParams`, `cookies()` são async.
- Estado compartilhável (filtro, aba, página) na URL. Link é `<a>`/`Link`; ação é `<button>`.
- Formulário: Server Action + `useActionState` (erro) + `useFormStatus` (pendente); funciona sem perder o digitado.
- Elementos nativos ou a biblioteca acessível que o projeto já usa (Radix, React Aria). Não reescrever diálogo, menu ou combobox à mão.

- Performance percebida: listas longas (> ~50) virtualizadas; busca com debounce ~300 ms; evitar import de barril em biblioteca grande; analytics depois da hidratação. Medir CLS em rede lenta, sem cache, 390 e 1440 px, incluindo saltos após interação.

## 2. Tailwind
Detectar v3 (`tailwind.config`) ou v4 (`@theme` no CSS) antes de escrever classe. Na v4: `ring` passou a 1px (antigo = `ring-3`); borda padrão é `currentColor`; `shadow`/`rounded`/`blur` mudaram um degrau de nome; `outline-hidden` substitui o antigo `outline-none`; `hover:` só em aparelho com hover; `button` vem com `cursor: default`; placeholder a 50% (medir).

## 3. Base de CSS
Fica no `globals.css` (é arquivo de tokens/base; é o único lugar onde estes literais moram).
```css
:root { color-scheme: light dark; -webkit-tap-highlight-color: transparent; }
:focus-visible { outline: 2px solid var(--accent-text, #0A5FD9); outline-offset: 2px; } /* papel "accent (texto/link)" */
html { scroll-padding-top: var(--header-h, 0px); }           /* foco não coberto */
.app-bottom { padding-bottom: max(16px, env(safe-area-inset-bottom)); }
.screen { min-height: 100dvh; }
input, select, textarea { font-size: max(16px, 1em); }       /* evita zoom no iOS */
.num { font-variant-numeric: tabular-nums; }
h1, h2, h3 { text-wrap: balance; } p { text-wrap: pretty; }
@media (prefers-reduced-motion: reduce) {
  html { scroll-behavior: auto; }
  /* por componente: trocar deslocamento/escala por fade; não zerar todo o feedback */
  .motion-move { animation-name: fade-in; transform: none; transition-property: opacity, color, background-color; }
}
@keyframes fade-in { from { opacity: 0 } }
@media (prefers-reduced-transparency: reduce) { .material { background: var(--surface); backdrop-filter: none; } }
```
`viewport-fit=cover` é necessário para `env()` valer. Nunca bloquear zoom.

Web que não parece "site dentro do celular":
- Hover dentro de `@media (hover: hover) and (pointer: fine)`.
- `overscroll-behavior`: `none` na raiz só em app com scroll próprio (documento comum mantém o pull-to-refresh), `contain` em sheet e lista interna; `touch-action` nos arrastáveis.
- `user-select: none` só em controles; `theme-color` por esquema de cor.
- `svh` em hero, `dvh` em casca de app; `interactive-widget=resizes-content` no viewport quando o teclado cobre a ação.

Defeitos comuns de produção: avisar antes de perder alteração não salva; `aria-live` em toast e validação; skip link e hierarquia de títulos; `spellCheck={false}` em e-mail e código; data e hora sem erro de hidratação; `min-width: 0` para truncar dentro de flex.

## 4. Expo / React Native
Estável: SDK 58 (RN 0.88, iOS 27). SDK 59 em beta. https://expo.dev/changelog/sdk-58

- **Navegação:** Expo Router; stack nativa. Tabs: `expo-router/native-tabs` (SDK 58+; `unstable-native-tabs` no 55–57), `.Icon sf=… md=…`, máximo 5 no Android, altura da barra não é mensurável. Projeto com tab bar própria: manter e corrigir. https://docs.expo.dev/router/advanced/native-tabs/
- **Ícones:** `expo-symbols` com `name={{ ios: 'info.circle', android: 'info', web: 'info' }}`; string simples só renderiza no iOS. https://docs.expo.dev/versions/latest/sdk/symbols/
- **Liquid Glass:** `expo-glass-effect`, iOS 26+. Fora disso é `View` comum: **definir fundo**. Checar `isLiquidGlassAvailable()` e Reduce Transparency; não usar `opacity < 1` no `GlassView` nem nos pais. https://docs.expo.dev/versions/latest/sdk/glass-effect/
- **Insets:** `react-native-safe-area-context`; em scroll, `contentInsetAdjustmentBehavior="automatic"`.
- **Cor:** tokens com `useColorScheme()`; cores semânticas nativas com `PlatformColor` (iOS) quando o projeto não tiver paleta própria.
- **Texto:** não desligar `allowFontScaling`; onde o layout é rígido, `maxFontSizeMultiplier` ≥ 1,4 e testar.
- **Listas:** `FlatList`/`FlashList` com `keyExtractor`; nunca `map` dentro de `ScrollView` para lista longa; `ListEmptyComponent`, `RefreshControl`.
- **Animação:** Reanimated (UI thread); `useReducedMotion()`. Gesto: Gesture Handler.
- **Teclado:** botão primário continua visível; `returnKeyType` encadeia campos; `keyboardShouldPersistTaps="handled"` em formulário e busca; a solução de teclado é a que o projeto já usa (para acompanhar o teclado, `react-native-keyboard-controller`, só com ok para instalar).
- **Antes de montar na mão:** ver stack nativa, `formSheet`, tabs nativas, `RefreshControl`, `@expo/ui` (SDK 56+). No Android o `formSheet` tem até 3 detents, sem grabber nem header.
- **Glass:** checar também `isGlassEffectAPIAvailable()`.
- **Armadilha:** `{count && <X/>}` com 0 e texto fora de `<Text>` derrubam o app.
- **Voltar no Android:** `android.predictiveBackGestureEnabled` é `false` por padrão no Expo; ligar só depois de testar os back handlers.
- **Performance:** item de lista memoizado, sem objeto ou função inline no `renderItem`; `expo-image` para imagem remota.
- **Haptics:** `expo-haptics` em seleção, sucesso e erro; nunca em toda batida.

## 5. Componente tocável de referência
Sem literal: tudo de `theme`; texto vem por prop.
```tsx
export function Button({ children, onPress, loading, disabled, accessibilityLabel }: ButtonProps) {
  const t = useTheme();
  return (
    <Pressable
      onPress={onPress}
      disabled={loading || disabled}
      accessibilityRole="button"
      accessibilityLabel={accessibilityLabel}
      accessibilityState={{ disabled: !!disabled, busy: !!loading }}
      android_ripple={{ color: t.color.ripple }}
      style={({ pressed }) => [
        styles(t).base,
        pressed && Platform.OS === 'ios' && styles(t).pressed,
        disabled && styles(t).disabled,
      ]}>
      {loading ? <ActivityIndicator color={t.color.onAccent} />
               : <Text variant="headline" tone="onAccent">{children}</Text>}
    </Pressable>
  );
}
// theme/tokens.ts
export const size = { touch: Platform.select({ ios: 44, android: 48, default: 44 }) };
export const opacity = { pressed: 0.7, disabled: 0.4 };
```
Se o projeto usa outra forma de tema (NativeWind, Unistyles), seguir a dele. Manter a largura no loading. Na web: `<button>` com `aria-busy`, variantes (cva ou o padrão do projeto) e os mesmos estados.

## 6. Verificação
Usar os scripts do projeto. Uma tarefa pesada por vez (build, simulador, emulador, testes).

| Web | Mobile |
|---|---|
| `lint_ui.py` e `probe.js` desta skill | `lint_ui.py` desta skill |
| tipos, lint, build | tipos, lint, `npx expo-doctor` |
| 320 / 390 / 768 / 1440 px, claro e escuro | menor iPhone alvo, um Android com gestos, fonte grande |
| teclado do começo ao fim | VoiceOver e TalkBack no fluxo principal |
| Lighthouse/axe (100 não prova conformidade) | rotação/dobrável se o app permite |

Sem aparelho ou navegador disponível: entregar dizendo exatamente o que não foi visto.
