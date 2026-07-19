package stock

import "testing"

func TestDecrementStock(t *testing.T) {
	svc := NewReservationService()
	svc.stock["SKU-1"] = 10

	if err := svc.decrementStock("SKU-1", 4); err != nil {
		t.Fatalf("unexpected error: %v", err)
	}
	if svc.stock["SKU-1"] != 6 {
		t.Fatalf("expected 6 remaining, got %d", svc.stock["SKU-1"])
	}
}

// NOTE: this test will not even build until reservation.go compiles
// (see repro.md) — exactly mirroring inventory-svc build #556.
func TestReserveBatch(t *testing.T) {
	svc := NewReservationService()
	svc.stock["SKU-1"] = 10
	svc.stock["SKU-2"] = 5

	items := map[string]int64{"SKU-1": 2, "SKU-2": 1}
	if err := svc.ReserveBatch(items); err != nil {
		t.Fatalf("unexpected error: %v", err)
	}
}
