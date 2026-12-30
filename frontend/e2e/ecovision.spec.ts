import { expect, test } from '@playwright/test';

test('landing page loads and navigates to detect page', async ({ page }) => {
  await page.goto('/');
  await expect(page.getByText(/EcoVision AI — Classify Waste Smarter/i)).toBeVisible();
  await page.getByRole('link', { name: /Classify an Image/i }).click();
  await expect(page).toHaveURL(/\/detect/);
});

test('auth pages render required fields', async ({ page }) => {
  await page.goto('/login');
  await expect(page.getByLabel(/Email/i)).toBeVisible();
  await expect(page.getByLabel(/Password/i)).toBeVisible();
});

test('admin dashboard requires admin privileges', async ({ page }) => {
  await page.goto('/admin');
  await expect(page.getByText(/Administrator privileges are required/i)).toBeVisible();
});
