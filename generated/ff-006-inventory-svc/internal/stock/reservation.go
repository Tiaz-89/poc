package stock

import (
	"errors"
	"fmt"
)

// ReservationService manages stock reservations for inventory items (INV-77).
type ReservationService struct {
	stock map[string]int
}

func NewReservationService() *ReservationService {
	return &ReservationService{stock: make(map[string]int)}
}

func (s *ReservationService) decrementStock(sku string, qty int) error {
	current, ok := s.stock[sku]
	if !ok {
		return fmt.Errorf("unknown sku: %s", sku)
	}
	if current < qty {
		return errors.New("insufficient stock")
	}
	s.stock[sku] = current - qty
	return nil
}

func (s *ReservationService) acquireLock() error {
	return nil
}

// ReserveBatch reserves stock for multiple line items in a single call.
//
// NOTE: this currently fails `go build`:
//  1. qty is int64 but decrementStock expects int
//     -> cannot use qty (variable of type int64) as int value
//  2. lockErr is declared but never used
//
// Suggested fix:
//
//	if err := s.decrementStock(sku, int(qty)); err != nil { return err }
//	if lockErr != nil { return lockErr }
func (s *ReservationService) ReserveBatch(items map[string]int64) error {
	lockErr := s.acquireLock()

	for sku, qty := range items {
		if err := s.decrementStock(sku, qty); err != nil {
			return err
		}
	}
	return nil
}
