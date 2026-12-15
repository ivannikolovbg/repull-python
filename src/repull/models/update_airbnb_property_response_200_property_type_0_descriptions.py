from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateAirbnbPropertyResponse200PropertyType0Descriptions")



@_attrs_define
class UpdateAirbnbPropertyResponse200PropertyType0Descriptions:
    """ The property's shared texts (one copy, not per language). A room's own name, summary, space, access, interaction and
    notes override them for that room.

        Attributes:
            name (None | str | Unset):
            summary (None | str | Unset):
            space (None | str | Unset):
            access (None | str | Unset):
            interaction (None | str | Unset):
            notes (None | str | Unset):
            neighborhood_overview (None | str | Unset):
            transit (None | str | Unset):
            directions (None | str | Unset):
            house_manual (None | str | Unset):
     """

    name: None | str | Unset = UNSET
    summary: None | str | Unset = UNSET
    space: None | str | Unset = UNSET
    access: None | str | Unset = UNSET
    interaction: None | str | Unset = UNSET
    notes: None | str | Unset = UNSET
    neighborhood_overview: None | str | Unset = UNSET
    transit: None | str | Unset = UNSET
    directions: None | str | Unset = UNSET
    house_manual: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        summary: None | str | Unset
        if isinstance(self.summary, Unset):
            summary = UNSET
        else:
            summary = self.summary

        space: None | str | Unset
        if isinstance(self.space, Unset):
            space = UNSET
        else:
            space = self.space

        access: None | str | Unset
        if isinstance(self.access, Unset):
            access = UNSET
        else:
            access = self.access

        interaction: None | str | Unset
        if isinstance(self.interaction, Unset):
            interaction = UNSET
        else:
            interaction = self.interaction

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        neighborhood_overview: None | str | Unset
        if isinstance(self.neighborhood_overview, Unset):
            neighborhood_overview = UNSET
        else:
            neighborhood_overview = self.neighborhood_overview

        transit: None | str | Unset
        if isinstance(self.transit, Unset):
            transit = UNSET
        else:
            transit = self.transit

        directions: None | str | Unset
        if isinstance(self.directions, Unset):
            directions = UNSET
        else:
            directions = self.directions

        house_manual: None | str | Unset
        if isinstance(self.house_manual, Unset):
            house_manual = UNSET
        else:
            house_manual = self.house_manual


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if name is not UNSET:
            field_dict["name"] = name
        if summary is not UNSET:
            field_dict["summary"] = summary
        if space is not UNSET:
            field_dict["space"] = space
        if access is not UNSET:
            field_dict["access"] = access
        if interaction is not UNSET:
            field_dict["interaction"] = interaction
        if notes is not UNSET:
            field_dict["notes"] = notes
        if neighborhood_overview is not UNSET:
            field_dict["neighborhoodOverview"] = neighborhood_overview
        if transit is not UNSET:
            field_dict["transit"] = transit
        if directions is not UNSET:
            field_dict["directions"] = directions
        if house_manual is not UNSET:
            field_dict["houseManual"] = house_manual

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_summary(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        summary = _parse_summary(d.pop("summary", UNSET))


        def _parse_space(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        space = _parse_space(d.pop("space", UNSET))


        def _parse_access(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        access = _parse_access(d.pop("access", UNSET))


        def _parse_interaction(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        interaction = _parse_interaction(d.pop("interaction", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        def _parse_neighborhood_overview(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        neighborhood_overview = _parse_neighborhood_overview(d.pop("neighborhoodOverview", UNSET))


        def _parse_transit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        transit = _parse_transit(d.pop("transit", UNSET))


        def _parse_directions(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        directions = _parse_directions(d.pop("directions", UNSET))


        def _parse_house_manual(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        house_manual = _parse_house_manual(d.pop("houseManual", UNSET))


        update_airbnb_property_response_200_property_type_0_descriptions = cls(
            name=name,
            summary=summary,
            space=space,
            access=access,
            interaction=interaction,
            notes=notes,
            neighborhood_overview=neighborhood_overview,
            transit=transit,
            directions=directions,
            house_manual=house_manual,
        )


        update_airbnb_property_response_200_property_type_0_descriptions.additional_properties = d
        return update_airbnb_property_response_200_property_type_0_descriptions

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
