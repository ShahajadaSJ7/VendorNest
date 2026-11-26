import { expect, test } from "@playwright/test";

async function signIn(page, phone) {
  await page.goto("/sign-in");
  await page.locator("#phone").fill(phone);
  await page.getByRole("button", { name: "Send code" }).click();
  await page.locator("#otp").fill("123456");
  await page.getByRole("button", { name: "Sign in" }).click();
  await expect(page.getByRole("heading", { name: "Tenders" })).toBeVisible();
}

test("sealed bid, statement, award, plan and waiver", async ({ page }) => {
  await page.goto("/");
  await expect(page.getByRole("heading", { level: 1 })).toContainText("feature phone");
  await expect(page.locator(".sms")).toContainText("বিড");

  await signIn(page, "01911000001");
  await page.getByRole("link", { name: /T104/ }).click();
  await expect(page.getByText(/sealed bid/i).first()).toBeVisible();
  await page.getByRole("button", { name: "Verified reach" }).click();
  await expect(page.getByText(/Free for this anchor buyer/)).toBeVisible();
  await page.getByRole("button", { name: "Feature this tender" }).click();
  await expect(page.getByText("P1003")).toBeVisible();
  await page.locator("#boost-otp").fill("123456");
  await page.getByRole("button", { name: "Finish charge" }).click();
  await expect(page.getByText("Charge settled")).toBeVisible();
  await expect(page.getByText("84500")).toHaveCount(0);

  await page.getByRole("link", { name: "Simulator" }).click();
  await page.locator("#handset").fill("01911000002");
  await page.getByRole("button", { name: /Dial/ }).click();
  await expect(page.getByRole("log")).toContainText("VendorNest");
  await page.getByRole("button", { name: "Key 1" }).click();
  await expect(page.getByRole("log")).toContainText("Open tenders");
  await page.getByRole("button", { name: "Key 1" }).click();
  await expect(page.getByRole("log")).toContainText("Enter bid");
  await page.getByRole("button", { name: "Key 1" }).click();
  await expect(page.getByRole("log")).toContainText("Amount in BDT");
  await page.getByLabel("USSD reply").fill("84500");
  await page.getByRole("button", { name: "Send" }).click();
  await expect(page.getByRole("log")).toContainText("Quantity");
  await page.getByLabel("USSD reply").fill("2000");
  await page.getByRole("button", { name: "Send" }).click();
  await expect(page.getByRole("log")).toContainText("Days to deliver");
  await page.getByLabel("USSD reply").fill("7");
  await page.getByRole("button", { name: "Send" }).click();
  await expect(page.getByRole("log")).toContainText("Seal it");
  await page.getByRole("button", { name: "Key 1" }).click();
  await expect(page.getByRole("log")).toContainText("Signing code");
  await page.getByLabel("USSD reply").fill("123456");
  await page.getByRole("button", { name: "Send" }).click();
  await expect(page.getByRole("log")).toContainText("Sealed");

  await page.getByRole("link", { name: "Tenders" }).click();
  await page.getByRole("link", { name: /T104/ }).click();
  await expect(page.getByText("1 sealed bid")).toBeVisible();
  await expect(page.getByText("84,500")).toHaveCount(0);
  await expect(page.getByText("84500")).toHaveCount(0);

  await page.getByRole("link", { name: "Tenders" }).click();
  await page.getByRole("link", { name: /T098/ }).click();
  await expect(page.getByRole("cell", { name: "184,000" }).or(page.getByRole("cell", { name: "1,84,000" }))).toBeVisible();
  await expect(page.getByText("Trade licence reviewed by our team").first()).toBeVisible();

  const pdf = await page.evaluate(async () => {
    const id = location.pathname.split("/").pop();
    const token = localStorage.getItem("vendornest_token");
    const response = await fetch(`/api/tenders/${id}/comparison.pdf`, {
      headers: { Authorization: `Token ${token}` },
    });
    return { status: response.status, type: response.headers.get("content-type") };
  });
  expect(pdf.status).toBe(200);
  expect(pdf.type).toContain("pdf");

  await page.getByRole("radio").first().check();
  await page.getByRole("button", { name: "Award work order" }).click();
  await expect(page.getByRole("button", { name: "Download work order PDF" })).toBeVisible();
  await page.locator("#complete-otp").fill("123456");
  await page.getByRole("button", { name: "Confirm completion" }).click();
  await expect(page.getByText("Waiting for the other side")).toBeVisible();

  await page.getByRole("button", { name: "Sign out" }).click();
  await signIn(page, "01911000002");
  await page.getByRole("link", { name: /T098/ }).click();
  await page.locator("#complete-otp").fill("123456");
  await page.getByRole("button", { name: "Confirm completion" }).click();
  await page.locator("#stars").fill("5");
  await page.locator("#comment").fill("Delivered on time.");
  await page.getByRole("button", { name: "Save rating" }).click();
  await expect(page.getByText("Rating saved")).toBeVisible();

  await page.getByRole("button", { name: "Sign out" }).click();
  await signIn(page, "01911000003");
  await page.getByRole("link", { name: "Seller plans" }).click();
  await expect(page.getByText("Pilot price, to be validated").first()).toBeVisible();
  const pro = page.locator("article").filter({ has: page.getByRole("heading", { name: "Pro", exact: true }) });
  await pro.locator("input[type=checkbox]").check();
  await pro.getByRole("button", { name: "Continue" }).click();
  await expect(page.getByText(/Current plan:\s*pro/i)).toBeVisible();

  await page.getByRole("button", { name: "Sign out" }).click();
  await signIn(page, "01911000004");
  await page.getByRole("link", { name: "Client waiver" }).click();
  await page.getByRole("button", { name: "Request waiver" }).click();
  await expect(page.getByText("requested")).toBeVisible();

  await page.getByRole("button", { name: "Sign out" }).click();
  await signIn(page, "01911000001");
  await page.getByRole("link", { name: "Client waiver" }).click();
  await page.getByRole("button", { name: "Approve" }).click();
  await expect(page.getByText("approved")).toBeVisible();
});
