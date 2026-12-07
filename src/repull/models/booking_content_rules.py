from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.booking_content_rules_age_restriction_type_0 import BookingContentRulesAgeRestrictionType0
  from ..models.booking_content_rules_check_in import BookingContentRulesCheckIn
  from ..models.booking_content_rules_check_out import BookingContentRulesCheckOut
  from ..models.booking_content_rules_children import BookingContentRulesChildren





T = TypeVar("T", bound="BookingContentRules")



@_attrs_define
class BookingContentRules:
    """ House rules and stay terms as the property's Booking.com policies page states them. Extranet-connected properties
    only; null until that page has been read.

        Attributes:
            check_in (BookingContentRulesCheckIn | Unset):
            check_out (BookingContentRulesCheckOut | Unset):
            house_rules (list[str] | Unset): e.g. `Pets are not allowed.`
            children (BookingContentRulesChildren | Unset):
            age_restriction (BookingContentRulesAgeRestrictionType0 | None | Unset):
            internet (None | str | Unset):
            parking (None | str | Unset):
            damage_deposit (None | str | Unset):
            additional_charges (list[str] | Unset): e.g. a city or environment fee not included in the price.
            accepted_cards (list[str] | Unset):
            check_in_method (list[str] | Unset): How guests get in, and what to do if that fails.
            max_length_of_stay (int | None | Unset): Longest stay in nights.
     """

    check_in: BookingContentRulesCheckIn | Unset = UNSET
    check_out: BookingContentRulesCheckOut | Unset = UNSET
    house_rules: list[str] | Unset = UNSET
    children: BookingContentRulesChildren | Unset = UNSET
    age_restriction: BookingContentRulesAgeRestrictionType0 | None | Unset = UNSET
    internet: None | str | Unset = UNSET
    parking: None | str | Unset = UNSET
    damage_deposit: None | str | Unset = UNSET
    additional_charges: list[str] | Unset = UNSET
    accepted_cards: list[str] | Unset = UNSET
    check_in_method: list[str] | Unset = UNSET
    max_length_of_stay: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.booking_content_rules_age_restriction_type_0 import BookingContentRulesAgeRestrictionType0
        from ..models.booking_content_rules_check_in import BookingContentRulesCheckIn
        from ..models.booking_content_rules_check_out import BookingContentRulesCheckOut
        from ..models.booking_content_rules_children import BookingContentRulesChildren
        check_in: dict[str, Any] | Unset = UNSET
        if not isinstance(self.check_in, Unset):
            check_in = self.check_in.to_dict()

        check_out: dict[str, Any] | Unset = UNSET
        if not isinstance(self.check_out, Unset):
            check_out = self.check_out.to_dict()

        house_rules: list[str] | Unset = UNSET
        if not isinstance(self.house_rules, Unset):
            house_rules = self.house_rules



        children: dict[str, Any] | Unset = UNSET
        if not isinstance(self.children, Unset):
            children = self.children.to_dict()

        age_restriction: dict[str, Any] | None | Unset
        if isinstance(self.age_restriction, Unset):
            age_restriction = UNSET
        elif isinstance(self.age_restriction, BookingContentRulesAgeRestrictionType0):
            age_restriction = self.age_restriction.to_dict()
        else:
            age_restriction = self.age_restriction

        internet: None | str | Unset
        if isinstance(self.internet, Unset):
            internet = UNSET
        else:
            internet = self.internet

        parking: None | str | Unset
        if isinstance(self.parking, Unset):
            parking = UNSET
        else:
            parking = self.parking

        damage_deposit: None | str | Unset
        if isinstance(self.damage_deposit, Unset):
            damage_deposit = UNSET
        else:
            damage_deposit = self.damage_deposit

        additional_charges: list[str] | Unset = UNSET
        if not isinstance(self.additional_charges, Unset):
            additional_charges = self.additional_charges



        accepted_cards: list[str] | Unset = UNSET
        if not isinstance(self.accepted_cards, Unset):
            accepted_cards = self.accepted_cards



        check_in_method: list[str] | Unset = UNSET
        if not isinstance(self.check_in_method, Unset):
            check_in_method = self.check_in_method



        max_length_of_stay: int | None | Unset
        if isinstance(self.max_length_of_stay, Unset):
            max_length_of_stay = UNSET
        else:
            max_length_of_stay = self.max_length_of_stay


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if check_in is not UNSET:
            field_dict["checkIn"] = check_in
        if check_out is not UNSET:
            field_dict["checkOut"] = check_out
        if house_rules is not UNSET:
            field_dict["houseRules"] = house_rules
        if children is not UNSET:
            field_dict["children"] = children
        if age_restriction is not UNSET:
            field_dict["ageRestriction"] = age_restriction
        if internet is not UNSET:
            field_dict["internet"] = internet
        if parking is not UNSET:
            field_dict["parking"] = parking
        if damage_deposit is not UNSET:
            field_dict["damageDeposit"] = damage_deposit
        if additional_charges is not UNSET:
            field_dict["additionalCharges"] = additional_charges
        if accepted_cards is not UNSET:
            field_dict["acceptedCards"] = accepted_cards
        if check_in_method is not UNSET:
            field_dict["checkInMethod"] = check_in_method
        if max_length_of_stay is not UNSET:
            field_dict["maxLengthOfStay"] = max_length_of_stay

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.booking_content_rules_age_restriction_type_0 import BookingContentRulesAgeRestrictionType0
        from ..models.booking_content_rules_check_in import BookingContentRulesCheckIn
        from ..models.booking_content_rules_check_out import BookingContentRulesCheckOut
        from ..models.booking_content_rules_children import BookingContentRulesChildren
        d = dict(src_dict)
        _check_in = d.pop("checkIn", UNSET)
        check_in: BookingContentRulesCheckIn | Unset
        if isinstance(_check_in,  Unset):
            check_in = UNSET
        else:
            check_in = BookingContentRulesCheckIn.from_dict(_check_in)




        _check_out = d.pop("checkOut", UNSET)
        check_out: BookingContentRulesCheckOut | Unset
        if isinstance(_check_out,  Unset):
            check_out = UNSET
        else:
            check_out = BookingContentRulesCheckOut.from_dict(_check_out)




        house_rules = cast(list[str], d.pop("houseRules", UNSET))


        _children = d.pop("children", UNSET)
        children: BookingContentRulesChildren | Unset
        if isinstance(_children,  Unset):
            children = UNSET
        else:
            children = BookingContentRulesChildren.from_dict(_children)




        def _parse_age_restriction(data: object) -> BookingContentRulesAgeRestrictionType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                age_restriction_type_0 = BookingContentRulesAgeRestrictionType0.from_dict(data)



                return age_restriction_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BookingContentRulesAgeRestrictionType0 | None | Unset, data)

        age_restriction = _parse_age_restriction(d.pop("ageRestriction", UNSET))


        def _parse_internet(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        internet = _parse_internet(d.pop("internet", UNSET))


        def _parse_parking(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        parking = _parse_parking(d.pop("parking", UNSET))


        def _parse_damage_deposit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        damage_deposit = _parse_damage_deposit(d.pop("damageDeposit", UNSET))


        additional_charges = cast(list[str], d.pop("additionalCharges", UNSET))


        accepted_cards = cast(list[str], d.pop("acceptedCards", UNSET))


        check_in_method = cast(list[str], d.pop("checkInMethod", UNSET))


        def _parse_max_length_of_stay(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_length_of_stay = _parse_max_length_of_stay(d.pop("maxLengthOfStay", UNSET))


        booking_content_rules = cls(
            check_in=check_in,
            check_out=check_out,
            house_rules=house_rules,
            children=children,
            age_restriction=age_restriction,
            internet=internet,
            parking=parking,
            damage_deposit=damage_deposit,
            additional_charges=additional_charges,
            accepted_cards=accepted_cards,
            check_in_method=check_in_method,
            max_length_of_stay=max_length_of_stay,
        )


        booking_content_rules.additional_properties = d
        return booking_content_rules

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
