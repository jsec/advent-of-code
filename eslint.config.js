import myConfig from '@jarsec/eslint-config';

export default [
  { ignores: ['.venv/'] },
  ...myConfig,
  { rules: { 'unicorn/filename-case': 'off' } },
  {
    files: ['2018/**/*.js', '2021/**/*.js'],
    languageOptions: {
      globals: { module: 'writable', require: 'readonly' },
      sourceType: 'commonjs',
    },
    rules: {
      '@typescript-eslint/no-require-imports': 'off',
      'n/no-extraneous-require': 'off',
      'unicorn/prefer-module': 'off',
    },
  },
  {
    files: ['templates/**'],
    rules: { '@typescript-eslint/no-unused-vars': 'off' },
  },
];
