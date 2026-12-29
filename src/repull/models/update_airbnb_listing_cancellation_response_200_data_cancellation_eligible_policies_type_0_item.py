from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_airbnb_listing_cancellation_response_200_data_cancellation_eligible_policies_type_0_item_name_type_1 import UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemNameType1
from ..models.update_airbnb_listing_cancellation_response_200_data_cancellation_eligible_policies_type_0_item_name_type_2_type_1 import UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemNameType2Type1
from ..models.update_airbnb_listing_cancellation_response_200_data_cancellation_eligible_policies_type_0_item_name_type_3_type_1 import UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemNameType3Type1
from ..models.update_airbnb_listing_cancellation_response_200_data_cancellation_eligible_policies_type_0_item_stay_type_1 import UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemStayType1
from ..models.update_airbnb_listing_cancellation_response_200_data_cancellation_eligible_policies_type_0_item_stay_type_2_type_1 import UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemStayType2Type1
from ..models.update_airbnb_listing_cancellation_response_200_data_cancellation_eligible_policies_type_0_item_stay_type_3_type_1 import UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemStayType3Type1
from typing import cast






T = TypeVar("T", bound="UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0Item")



@_attrs_define
class UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0Item:
    """ 
        Attributes:
            id (str): Airbnb's policy id. Example: CANCEL_FIRM_14.
            name (None | UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemNameType1 |
                UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemNameType2Type1 |
                UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemNameType3Type1): Repull's
                short name, which `shortStayPolicy` also accepts. `null` for a long-stay or non-refundable id, or one Repull has
                no name for. Example: limited.
            stay (None | UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemStayType1 |
                UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemStayType2Type1 |
                UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemStayType3Type1): `short` =
                under 28 nights (`shortStayPolicy`), `long` = 28+ nights (`longStayPolicy`), `non_refundable` = the non-
                refundable option (`nonRefundable`). `null` for an id Repull does not know.
            deprecated (bool): Airbnb keeps it only on listings that already use it.
     """

    id: str
    name: None | UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemNameType1 | UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemNameType2Type1 | UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemNameType3Type1
    stay: None | UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemStayType1 | UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemStayType2Type1 | UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemStayType3Type1
    deprecated: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name: None | str
        if isinstance(self.name, UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemNameType1):
            name = self.name.value
        elif isinstance(self.name, UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemNameType2Type1):
            name = self.name.value
        elif isinstance(self.name, UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemNameType3Type1):
            name = self.name.value
        else:
            name = self.name

        stay: None | str
        if isinstance(self.stay, UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemStayType1):
            stay = self.stay.value
        elif isinstance(self.stay, UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemStayType2Type1):
            stay = self.stay.value
        elif isinstance(self.stay, UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemStayType3Type1):
            stay = self.stay.value
        else:
            stay = self.stay

        deprecated = self.deprecated


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "name": name,
            "stay": stay,
            "deprecated": deprecated,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        def _parse_name(data: object) -> None | UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemNameType1 | UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemNameType2Type1 | UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemNameType3Type1:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                name_type_1 = UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemNameType1(data)



                return name_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                name_type_2_type_1 = UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemNameType2Type1(data)



                return name_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                name_type_3_type_1 = UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemNameType3Type1(data)



                return name_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemNameType1 | UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemNameType2Type1 | UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemNameType3Type1, data)

        name = _parse_name(d.pop("name"))


        def _parse_stay(data: object) -> None | UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemStayType1 | UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemStayType2Type1 | UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemStayType3Type1:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                stay_type_1 = UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemStayType1(data)



                return stay_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                stay_type_2_type_1 = UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemStayType2Type1(data)



                return stay_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                stay_type_3_type_1 = UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemStayType3Type1(data)



                return stay_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemStayType1 | UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemStayType2Type1 | UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemStayType3Type1, data)

        stay = _parse_stay(d.pop("stay"))


        deprecated = d.pop("deprecated")

        update_airbnb_listing_cancellation_response_200_data_cancellation_eligible_policies_type_0_item = cls(
            id=id,
            name=name,
            stay=stay,
            deprecated=deprecated,
        )


        update_airbnb_listing_cancellation_response_200_data_cancellation_eligible_policies_type_0_item.additional_properties = d
        return update_airbnb_listing_cancellation_response_200_data_cancellation_eligible_policies_type_0_item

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
