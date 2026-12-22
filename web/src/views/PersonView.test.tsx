import { cleanup, fireEvent, render, screen } from "@testing-library/react";
import { afterEach, describe, expect, it } from "vitest";
import { PersonView } from "./PersonView";

afterEach(cleanup);
const reading = () => screen.getByRole("complementary").textContent ?? "";
const type = (label: string, value: string) =>
  fireEvent.change(screen.getByLabelText(new RegExp(`^${label}( (cm|kg))?$`)), { target: { value } });

describe("PersonView", () => {
  it("gives no reading until age and sex are known", () => {
    render(<PersonView cut={0.13} />);
    fireEvent.click(screen.getByText("Clear all answers"));
    expect(reading()).toContain("Give the age and sex");
    type("Age", "60");
    expect(reading()).toContain("Give the sex");
    fireEvent.click(screen.getByLabelText("Male"));
    expect(reading()).toContain("in 100");
  });

  it("holds the reading back while an answer is impossible", () => {
    render(<PersonView cut={0.13} />);
    type("Age", "7");
    expect(reading()).toContain("No reading yet");
    type("Age", "70");
    expect(reading()).toContain("in 100");
  });

  it("works out body mass index only from believable numbers", () => {
    render(<PersonView cut={0.13} />);
    type("Height", "170");
    type("Weight", "7");
    expect(screen.getByLabelText<HTMLInputElement>("Body mass index").value).toBe("28.3");
    type("Weight", "70");
    expect(screen.getByLabelText<HTMLInputElement>("Body mass index").value).toBe("24.2");
  });
});
