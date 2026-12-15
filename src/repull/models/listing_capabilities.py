from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.inventory_capabilities import InventoryCapabilities
  from ..models.listing_capabilities_pricing import ListingCapabilitiesPricing
  from ..models.listing_capabilities_rate_plans import ListingCapabilitiesRatePlans
  from ..models.pms_capabilities import PmsCapabilities
  from ..models.reservation_capabilities import ReservationCapabilities





T = TypeVar("T", bound="ListingCapabilities")



@_attrs_define
class ListingCapabilities:
    """ `GET /v1/listings/{id}` only. What the API can do with this listing: `reservations` (bookings, incl. several units
    in one booking), `inventory` (unit blocks and group holds), `ratePlans` (rate plans on its Booking.com / Expedia
    property). `pms` is present when a connected PMS manages it.

        Attributes:
            reservations (ReservationCapabilities | Unset): Which reservation writes the API performs for this listing (or,
                on `GET /v1/connect/{provider}`, for any listing of that connection). Derived from the PMS connector, the
                connection, and its write policy — a flag is true only when all three allow it.
            inventory (InventoryCapabilities | Unset): Unit blocks and group holds for this listing (or any listing of a
                connection): the connector, the connection and its write policy (`reservations.api`) must all allow it. A
                `false` flag answers `422 pms_write_unsupported` (or `409 pms_writes_off` / `no_connection`, as `notes` says).
            pms (PmsCapabilities | Unset): What the API does through a connected PMS beyond reservation writes, read from
                the same connector table the router uses — a `false` flag is a `422 pms_write_unsupported` naming the PMS.
            pricing (ListingCapabilitiesPricing | Unset):
            rate_plans (ListingCapabilitiesRatePlans | Unset): Rate plans (`/v1/listings/{id}/rate-plans`): the channels of
                this listing that have them. Airbnb and Vrbo have none.
     """

    reservations: ReservationCapabilities | Unset = UNSET
    inventory: InventoryCapabilities | Unset = UNSET
    pms: PmsCapabilities | Unset = UNSET
    pricing: ListingCapabilitiesPricing | Unset = UNSET
    rate_plans: ListingCapabilitiesRatePlans | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.inventory_capabilities import InventoryCapabilities
        from ..models.listing_capabilities_pricing import ListingCapabilitiesPricing
        from ..models.listing_capabilities_rate_plans import ListingCapabilitiesRatePlans
        from ..models.pms_capabilities import PmsCapabilities
        from ..models.reservation_capabilities import ReservationCapabilities
        reservations: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reservations, Unset):
            reservations = self.reservations.to_dict()

        inventory: dict[str, Any] | Unset = UNSET
        if not isinstance(self.inventory, Unset):
            inventory = self.inventory.to_dict()

        pms: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pms, Unset):
            pms = self.pms.to_dict()

        pricing: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pricing, Unset):
            pricing = self.pricing.to_dict()

        rate_plans: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rate_plans, Unset):
            rate_plans = self.rate_plans.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if reservations is not UNSET:
            field_dict["reservations"] = reservations
        if inventory is not UNSET:
            field_dict["inventory"] = inventory
        if pms is not UNSET:
            field_dict["pms"] = pms
        if pricing is not UNSET:
            field_dict["pricing"] = pricing
        if rate_plans is not UNSET:
            field_dict["ratePlans"] = rate_plans

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.inventory_capabilities import InventoryCapabilities
        from ..models.listing_capabilities_pricing import ListingCapabilitiesPricing
        from ..models.listing_capabilities_rate_plans import ListingCapabilitiesRatePlans
        from ..models.pms_capabilities import PmsCapabilities
        from ..models.reservation_capabilities import ReservationCapabilities
        d = dict(src_dict)
        _reservations = d.pop("reservations", UNSET)
        reservations: ReservationCapabilities | Unset
        if isinstance(_reservations,  Unset):
            reservations = UNSET
        else:
            reservations = ReservationCapabilities.from_dict(_reservations)




        _inventory = d.pop("inventory", UNSET)
        inventory: InventoryCapabilities | Unset
        if isinstance(_inventory,  Unset):
            inventory = UNSET
        else:
            inventory = InventoryCapabilities.from_dict(_inventory)




        _pms = d.pop("pms", UNSET)
        pms: PmsCapabilities | Unset
        if isinstance(_pms,  Unset):
            pms = UNSET
        else:
            pms = PmsCapabilities.from_dict(_pms)




        _pricing = d.pop("pricing", UNSET)
        pricing: ListingCapabilitiesPricing | Unset
        if isinstance(_pricing,  Unset):
            pricing = UNSET
        else:
            pricing = ListingCapabilitiesPricing.from_dict(_pricing)




        _rate_plans = d.pop("ratePlans", UNSET)
        rate_plans: ListingCapabilitiesRatePlans | Unset
        if isinstance(_rate_plans,  Unset):
            rate_plans = UNSET
        else:
            rate_plans = ListingCapabilitiesRatePlans.from_dict(_rate_plans)




        listing_capabilities = cls(
            reservations=reservations,
            inventory=inventory,
            pms=pms,
            pricing=pricing,
            rate_plans=rate_plans,
        )


        listing_capabilities.additional_properties = d
        return listing_capabilities

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
